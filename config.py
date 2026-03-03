# Global configuration and hyperparameters

# Simulation topology
NUM_RSUS = 5
NUM_FNS = 5
NUM_VEHICLES = 20

# Time / slots
DECISION_INTERVAL = 0.1  # seconds
EPISODES = 50
TASKS_PER_EPISODE = 200

# Bandwidths (simple constants for demo)
B_V2I = 10e6    # 10 MHz (bps) effective throughput proxy
B_R2F = 2e9     # 2 Gbps backhaul proxy

# Capacities (cycles/s)
FREQ_OBU_MIN, FREQ_OBU_MAX = 1.0e9, 2.0e9
FREQ_RSU = 5.0e9
FREQ_FN_MIN, FREQ_FN_MAX = 5.0e9, 2.0e10

# Task ranges
TASK_INPUT_MIN, TASK_INPUT_MAX = 0.5e6, 5.0e6     # bytes (0.5–5 MB)
TASK_CYCLES_MIN, TASK_CYCLES_MAX = 1.0e8, 1.0e9   # cycles
TASK_DEADLINE_MIN, TASK_DEADLINE_MAX = 0.5, 2.0   # seconds
TASK_PRIORITY_MIN, TASK_PRIORITY_MAX = 1, 5

# RL
STATE_DIM = 12         # example state size (env will build consistent vector)
ACTION_DIM = NUM_FNS   # FN selection only at FC
LR = 1e-3
GAMMA = 0.99
REPLAY_CAPACITY = 100_000
BATCH_SIZE = 64
TARGET_UPDATE = 1000
EPS_START, EPS_END, EPS_DECAY = 1.0, 0.05, 0.995

# Reward penalty for infeasible / dropped tasks
VIOLATION_PENALTY = 5.0

# Seeds
SEED = 42
