import numpy as np
import torch

import config as C
from tasks import generate_tasks
from vehicular_env import VECEnvironment
from controller import FogDQLController

def train(seed=C.SEED):
    rng = np.random.default_rng(seed)
    env = VECEnvironment(rng)
    fc = FogDQLController(state_dim=C.STATE_DIM, action_dim=C.ACTION_DIM)

    eps = C.EPS_START
    logs = []

    for ep in range(C.EPISODES):
        tasks = generate_tasks(C.TASKS_PER_EPISODE, C.NUM_VEHICLES, rng)
        ep_reward = 0.0
        for task in tasks:
            veh = env.vehicles[task.vehicle_id]
            rsu = env.rsus[task.vehicle_id % len(env.rsus)]
            Rv2i = env.chan.R_v2i()
            Rr2f = env.chan.R_r2f()

            # Step 1: try OBU
            obu_ok, Tloc = env.obu_feasible(veh, task)
            if obu_ok:
                succ = 1.0
                cpu_time = task.R_req / veh.C_n
                cost = cpu_time
                r, w = fc.reward(succ, Tloc, cost, violation=False)
                ep_reward += r
                continue

            # Step 2: try RSU
            rsu_ok, Trsu = env.rsu_feasible(rsu, task, Rv2i)
            if rsu_ok:
                succ = 1.0
                cpu_time = task.R_req / rsu.f_r
                comm_bits = task.S_in * 8.0
                cost = cpu_time + (comm_bits / 1e9)
                r, w = fc.reward(succ, Trsu, cost, violation=False)
                ep_reward += r
                continue

            # Step 3: FC state + DQL action over FNs
            s = env.fc_state(task, Rv2i, Rr2f)
            feasible = []
            for fidx, fn in enumerate(env.fns):
                Tfn = (task.S_in * 8.0) / Rv2i + (task.S_in * 8.0) / Rr2f + task.R_req / fn.f_f
                if Tfn <= task.D_max:
                    feasible.append(fidx)
            if not feasible:
                # all infeasible -> drop
                succ, Ttot, cost = 0.0, task.D_max * 2.0, 1.0
                r, w = fc.reward(succ, Ttot, cost, violation=True)
                fc.buf.push(s, 0, r, s, 1.0)
                fc.update()
                ep_reward += r
                continue

            a = fc.select_action(s, eps, feasible)
            fn = env.fns[a]
            # apply action
            Ttot = (task.S_in * 8.0) / Rv2i + (task.S_in * 8.0) / Rr2f + task.R_req / fn.f_f
            succ = 1.0 if Ttot <= task.D_max else 0.0
            cpu_time = task.R_req / fn.f_f
            comm_bits = task.S_in * 8.0 * 2
            cost = cpu_time + (comm_bits / 1e9)
            r, w = fc.reward(succ, Ttot, cost, violation=(succ==0.0))

            s2 = env.fc_state(task, Rv2i, Rr2f)  # placeholder next-state
            done = 0.0
            fc.buf.push(s, a, r, s2, done)
            fc.update()
            ep_reward += r

        eps = max(C.EPS_END, eps * C.EPS_DECAY)
        logs.append({"episode": ep+1, "reward": ep_reward, "epsilon": eps})
        print(f"[EP {ep+1:03d}] reward={ep_reward:.3f} eps={eps:.3f}")

    # save trained model
    torch.save(fc.q.state_dict(), "fc_qnet.pt")
    return logs

if __name__ == "__main__":
    train()
