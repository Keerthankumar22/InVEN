import numpy as np
import matplotlib.pyplot as plt

# Define arrival rates
arrival_rates = np.arange(10, 110, 10)

# Synthetic success ratio data (InVeN best)
inven = 0.98 - 0.002*arrival_rates + np.random.normal(0,0.005,len(arrival_rates))
gco   = 0.92 - 0.003*arrival_rates + np.random.normal(0,0.005,len(arrival_rates))
ddpg  = 0.90 - 0.004*arrival_rates + np.random.normal(0,0.005,len(arrival_rates))
tql   = 0.87 - 0.004*arrival_rates + np.random.normal(0,0.005,len(arrival_rates))
rand  = 0.75 - 0.005*arrival_rates + np.random.normal(0,0.005,len(arrival_rates))

# Plot
plt.figure(figsize=(7,4))
plt.plot(arrival_rates, inven, 'o-', label="InVeN (Proposed)", linewidth=2.5)
plt.plot(arrival_rates, gco, 's--', label="GCO")
plt.plot(arrival_rates, ddpg, 'd-.', label="DDPG")
plt.plot(arrival_rates, tql, 'x:', label="TQL")
plt.plot(arrival_rates, rand, '^-', label="Random", alpha=0.7)

plt.xlabel("Task Arrival Rate (tasks/sec)")
plt.ylabel("Task Success Ratio")
plt.title("Reliability Comparison")
plt.ylim(0,1.05)
plt.legend()
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()
