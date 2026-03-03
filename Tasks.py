import numpy as np
from dataclasses import dataclass
import config as C

@dataclass
class Task:
    vehicle_id: int
    task_id: int
    S_in: float         # input size in bytes
    R_req: float        # required cycles
    D_max: float        # deadline (s)
    priority: int

def generate_tasks(num_tasks, num_vehicles, rng):
    tasks = []
    for t in range(num_tasks):
        n = int(rng.integers(0, num_vehicles))
        S_in = float(rng.uniform(C.TASK_INPUT_MIN, C.TASK_INPUT_MAX))
        R_req = float(rng.uniform(C.TASK_CYCLES_MIN, C.TASK_CYCLES_MAX))
        D_max = float(rng.uniform(C.TASK_DEADLINE_MIN, C.TASK_DEADLINE_MAX))
        priority = int(rng.integers(C.TASK_PRIORITY_MIN, C.TASK_PRIORITY_MAX + 1))
        tasks.append(Task(vehicle_id=n, task_id=t, S_in=S_in, R_req=R_req, D_max=D_max, priority=priority))
    return tasks
