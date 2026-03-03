import numpy as np
import torch
import torch.optim as optim

import config as C
from dqnet import DuelingDQN
from replay import ReplayBuffer
from entropy_weights import entropy_based_weights

class FogDQLController:
    def __init__(self, state_dim, action_dim, device="cpu"):
        self.device = device
        self.q = DuelingDQN(state_dim, action_dim).to(self.device)
        self.t = DuelingDQN(state_dim, action_dim).to(self.device)
        self.t.load_state_dict(self.q.state_dict())
        self.opt = optim.Adam(self.q.parameters(), lr=C.LR)
        self.buf = ReplayBuffer(C.REPLAY_CAPACITY)
        self.steps = 0

    def select_action(self, state, epsilon, feasible_idx):
        if np.random.rand() < epsilon:
            return int(np.random.choice(feasible_idx))
        with torch.no_grad():
            s = torch.tensor(state, dtype=torch.float32, device=self.device).unsqueeze(0)
            qvals = self.q(s).cpu().numpy().squeeze(0)
            mask = np.full_like(qvals, -1e9, dtype=np.float32)
            mask[feasible_idx] = 0.0
            qvals = qvals + mask
            return int(np.argmax(qvals))

    def update(self, batch_size=C.BATCH_SIZE, gamma=C.GAMMA, target_update=C.TARGET_UPDATE):
        if len(self.buf) < batch_size:
            return
        s, a, r, s2, d = self.buf.sample(batch_size)
        s, a, r, s2, d = s.to(self.device), a.to(self.device), r.to(self.device), s2.to(self.device), d.to(self.device)

        # compute targets
        with torch.no_grad():
            next_q = self.t(s2).max(dim=1)[0]
            y = r + gamma * next_q * (1 - d)

        q_sa = self.q(s).gather(1, a.unsqueeze(1)).squeeze(1)
        loss = torch.nn.functional.mse_loss(q_sa, y)

        self.opt.zero_grad()
        loss.backward()
        self.opt.step()

        self.steps += 1
        if self.steps % target_update == 0:
            self.t.load_state_dict(self.q.state_dict())

    def reward(self, succ, T_total, cost, violation):
        # Adaptive weights from entropy-based routine (uses moving averages or immediate)
        w1, w2, w3, _ = entropy_based_weights(latency=T_total, cost=cost, success_prob=succ + 1e-6)
        r = w1 * succ - w2 * T_total - w3 * cost - C.VIOLATION_PENALTY * float(violation)
        return float(r), (w1, w2, w3)
