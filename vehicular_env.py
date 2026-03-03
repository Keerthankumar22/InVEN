import numpy as np
from dataclasses import dataclass
import config as C
from objectives import latency_obu, latency_rsu, latency_fog, success_indicator, resource_cost

@dataclass
class Vehicle:
    vid: int
    C_n: float   # OBU cycles/s

@dataclass
class RSU:
    rid: int
    f_r: float   # cycles/s
    util: float = 0.0

@dataclass
class FogNode:
    fid: int
    f_f: float   # cycles/s
    util: float = 0.0

class SimpleChannel:
    def __init__(self, rng, base_v2i=C.B_V2I, base_r2f=C.B_R2F):
        self.rng = rng
        self.base_v2i = base_v2i
        self.base_r2f = base_r2f

    def R_v2i(self):
        # fading proxy: random factor between 0.5 and 1.5
        return float(self.base_v2i * self.rng.uniform(0.5, 1.5))

    def R_r2f(self):
        return float(self.base_r2f * self.rng.uniform(0.5, 1.5))

class VECEnvironment:
    """
    Environment that tries OBU -> RSU -> FN sequence.
    Keeps simple moving averages for entropy inputs.
    """
    def __init__(self, rng):
        self.rng = rng
        self.vehicles = [Vehicle(v, self.rng.uniform(C.FREQ_OBU_MIN, C.FREQ_OBU_MAX))
                         for v in range(C.NUM_VEHICLES)]
        self.rsus = [RSU(r, C.FREQ_RSU) for r in range(C.NUM_RSUS)]
        self.fns = [FogNode(f, self.rng.uniform(C.FREQ_FN_MIN, C.FREQ_FN_MAX))
                    for f in range(C.NUM_FNS)]
        self.chan = SimpleChannel(self.rng)

        # running metrics for entropy weights (moving averages)
        self.ma_latency = 0.5
        self.ma_cost = 0.5
        self.ma_success = 0.5
        self.alpha_ma = 0.05  # moving average factor

    # ---------- Feasibility checks ----------
    def obu_feasible(self, vehicle, task):
        Tloc = latency_obu(task.R_req, vehicle.C_n)
        return (Tloc <= task.D_max), Tloc

    def rsu_feasible(self, rsu, task, R_v2i):
        T = latency_rsu(task.S_in, task.R_req, R_v2i, rsu.f_r)
        return (T <= task.D_max), T

    def fn_feasible(self, fn, task, R_v2i, R_r2f):
        T = latency_fog(task.S_in, task.R_req, R_v2i, R_r2f, fn.f_f)
        return (T <= task.D_max), T

    # ---------- State for FC ----------
    def fc_state(self, task, R_v2i, R_r2f):
        veh = self.vehicles[task.vehicle_id]
        rsu = self.rsus[task.vehicle_id % len(self.rsus)]
        s = np.array([
            rsu.util,                         # RSU load
            R_v2i / 1e6,                      # V2I in Mbps
            R_r2f / 1e9,                      # R2F in Gbps
            task.R_req / 1e9,                 # task cycles (Giga)
            task.S_in / 1e6,                  # input MB
            veh.C_n / 1e9,                    # OBU GHz
            rsu.f_r / 1e9,                    # RSU GHz
            np.mean([fn.f_f for fn in self.fns]) / 1e9,  # avg FN GHz
            task.D_max,
            task.priority,
            self.ma_latency,
            self.ma_success
        ], dtype=float)
        return s

    # ---------- Apply action: run on chosen FN ----------
    def apply_fn_action(self, fn_idx, task, R_v2i, R_r2f):
        fn = self.fns[fn_idx]
        T = latency_fog(task.S_in, task.R_req, R_v2i, R_r2f, fn.f_f)
        succ = success_indicator(T, task.D_max)

        cpu_time = task.R_req / fn.f_f
        comm_bits = (task.S_in * 8.0) * 2  # uplink + backhaul (bits)
        cost = resource_cost(cpu_time, comm_bits)

        # update moving averages
        self.ma_latency = (1 - self.alpha_ma) * self.ma_latency + self.alpha_ma * T
        self.ma_cost = (1 - self.alpha_ma) * self.ma_cost + self.alpha_ma * cost
        self.ma_success = (1 - self.alpha_ma) * self.ma_success + self.alpha_ma * succ

        return T, succ, cost
