import torch
import torch.nn as nn

class DuelingDQN(nn.Module):
    def __init__(self, state_dim, action_dim, hidden=128):
        super().__init__()
        self.feature = nn.Sequential(
            nn.Linear(state_dim, hidden),
            nn.ReLU(),
            nn.Linear(hidden, hidden),
            nn.ReLU(),
        )
        self.value = nn.Linear(hidden, 1)
        self.adv = nn.Linear(hidden, action_dim)

    def forward(self, x):
        z = self.feature(x)
        v = self.value(z)
        a = self.adv(z)
        q = v + (a - a.mean(dim=1, keepdim=True))
        return q
