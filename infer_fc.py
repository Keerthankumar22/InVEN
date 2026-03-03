import numpy as np
import torch

import config as C
from tasks import generate_tasks
from vehicular_env import VECEnvironment
from controller import FogDQLController

def infer(model_path="fc_qnet.pt", seed=C.SEED+1):
    rng = np.random.default_rng(seed)
    env = VECEnvironment(rng)
    fc = FogDQLController(state_dim=C.STATE_DIM, action_dim=C.ACTION_DIM)
    fc.q.load_state_dict(torch.load(model_path, map_location="cpu"))
    fc.t.load_state_dict(fc.q.state_dict())

    tasks = generate_tasks(50, C.NUM_VEHICLES, rng)
    total_succ = 0
    avg_delay = 0.0
    for task in tasks:
        veh = env.vehicles[task.vehicle_id]
        rsu = env.rsus[task.vehicle_id % len(env.rsus)]
        Rv2i = env.chan.R_v2i()
        Rr2f = env.chan.R_r2f()

        # try OBU
        obu_ok, Tloc = env.obu_feasible(veh, task)
        if obu_ok:
            total_succ += 1
            avg_delay += Tloc
            continue

        # try RSU
        rsu_ok, Trsu = env.rsu_feasible(rsu, task, Rv2i)
        if rsu_ok:
            total_succ += 1
            avg_delay += Trsu
            continue

        # FC decision over FNs (greedy)
        s = env.fc_state(task, Rv2i, Rr2f)
        feasible = []
        for fidx, fn in enumerate(env.fns):
            Tfn = (task.S_in * 8.0) / Rv2i + (task.S_in * 8.0) / Rr2f + task.R_req / fn.f_f
            if Tfn <= task.D_max:
                feasible.append(fidx)
        if not feasible:
            # drop; count as failure
            continue
        a = fc.select_action(s, epsilon=0.0, feasible_idx=feasible)
        fn = env.fns[a]
        Ttot = (task.S_in * 8.0) / Rv2i + (task.S_in * 8.0) / Rr2f + task.R_req / fn.f_f
        total_succ += 1 if Ttot <= task.D_max else 0
        avg_delay += Ttot

    if len(tasks) > 0:
        avg_delay /= len(tasks)
    succ_rate = total_succ / len(tasks)
    print(f"[INFER] success_rate={succ_rate:.3f}, avg_delay={avg_delay:.4f}s")

if __name__ == "__main__":
    infer()
