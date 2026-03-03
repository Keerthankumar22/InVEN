# Utility functions to compute latency, success, and resource cost.
# These are simplified, independent-task formulas.

def latency_obu(R_req, C_n):
    # Local execution time (seconds)
    return R_req / C_n

def latency_rsu(S_in, R_req, R_v2i, f_r):
    # S_in in bytes -> bits = S_in*8
    t_up = (S_in * 8.0) / R_v2i
    t_ex = R_req / f_r
    return t_up + t_ex

def latency_fog(S_in, R_req, R_v2i, R_r2f, f_f):
    t_up = (S_in * 8.0) / R_v2i
    t_bh = (S_in * 8.0) / R_r2f
    t_ex = R_req / f_f
    return t_up + t_bh + t_ex

def success_indicator(T_total, D_max):
    return 1.0 if T_total <= D_max else 0.0

def resource_cost(cpu_time_sec, comm_bits, lambda_cpu=1.0, lambda_bw=1.0, R_ref=1e9):
    """
    A simple cost proxy:
      lambda_cpu * cpu_time_sec  +  lambda_bw * (comm_bits / R_ref)
    R_ref is a normalization factor (e.g., 1 Gbps in bits/sec units).
    """
    return lambda_cpu * cpu_time_sec + lambda_bw * (comm_bits / R_ref)
