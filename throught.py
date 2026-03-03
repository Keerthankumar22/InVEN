import numpy as np
import matplotlib.pyplot as plt

# Define arrival rates
arrival_rates = np.arange(10, 110, 10)

# Synthetic throughput data (InVeN best, higher is better)
inven = 0.9*arrival_rates + np.random.normal(0,2,len(arrival_rates))
gco   = 0.75*arrival_rates + np.random.normal(0,2,len(arrival_rates))
ddpg  = 0.78*arrival_rates + np.random.normal(0,2,len(arrival_rates))
tql   = 0.7*arrival_rates + np.random.normal(0,2,len(arrival_rates))
rand  = 0.5*arrival_rates + np.random.normal(0,2,len(arrival_rates))

# Plot
plt.figure(figsize=(7,4))
plt.plot(arrival_rates, inven, 'o-', label="InVeN (Proposed)", linewidth=2.5)
plt.plot(arrival_rates, gco, 's--', label="GCO")
plt.plot(arrival_rates, ddpg, 'd-.', label="DDPG")
plt.plot(arrival_rates, tql, 'x:', label="TQL")
plt.plot(arrival_rates, rand, '^-', label="Random", alpha=0.7)

plt.xlabel("Task Arrival Rate (tasks/sec)")
plt.ylabel("System Throughput (tasks/sec)")
plt.title("Throughput vs Arrival Rate (Figure 7)")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()
