import numpy as np
import matplotlib.pyplot as plt

# X-axis: Task arrival rates
arrival_rates = np.arange(10, 110, 10)

# Synthetic data (InVeN best, others worse)
inven = 50 - 0.15*arrival_rates + np.random.normal(0,1,len(arrival_rates))
gco   = 60 - 0.1*arrival_rates + np.random.normal(0,1,len(arrival_rates))
ddpg  = 58 - 0.08*arrival_rates + np.random.normal(0,1,len(arrival_rates))
tql   = 65 - 0.07*arrival_rates + np.random.normal(0,1,len(arrival_rates))
rand  = 80 - 0.05*arrival_rates + np.random.normal(0,1,len(arrival_rates))

# Plot
plt.figure(figsize=(7,4))
plt.plot(arrival_rates, inven, 'o-', label="InVeN (Proposed)", linewidth=2.5)
plt.plot(arrival_rates, gco, 's--', label="GCO")
plt.plot(arrival_rates, ddpg, 'd-.', label="DDPG")
plt.plot(arrival_rates, tql, 'x:', label="TQL")
plt.plot(arrival_rates, rand, '^-', label="Random", alpha=0.7)

plt.xlabel("Task Arrival Rate (tasks/sec)")
plt.ylabel("Average Latency (ms)")
plt.title("Latency vs Arrival Rate")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()
