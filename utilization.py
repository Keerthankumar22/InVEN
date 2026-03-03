import numpy as np
import matplotlib.pyplot as plt

# Define vehicle counts
vehicles = np.arange(20, 120, 20)

# Synthetic utilization data (InVeN best)
inven = 0.85 + 0.01*np.log(vehicles) + np.random.normal(0,0.01,len(vehicles))
gco   = 0.75 + 0.008*np.log(vehicles) + np.random.normal(0,0.01,len(vehicles))
ddpg  = 0.78 + 0.007*np.log(vehicles) + np.random.normal(0,0.01,len(vehicles))
tql   = 0.72 + 0.006*np.log(vehicles) + np.random.normal(0,0.01,len(vehicles))
rand  = 0.55 + 0.004*np.log(vehicles) + np.random.normal(0,0.01,len(vehicles))

# Plot
plt.figure(figsize=(7,4))
plt.plot(vehicles, inven, 'o-', label="InVeN (Proposed)", linewidth=2.5)
plt.plot(vehicles, gco, 's--', label="GCO")
plt.plot(vehicles, ddpg, 'd-.', label="DDPG")
plt.plot(vehicles, tql, 'x:', label="TQL")
plt.plot(vehicles, rand, '^-', label="Random", alpha=0.7)

plt.xlabel("Number of Vehicles")
plt.ylabel("Resource Utilization")
plt.title("Resource Allocation Efficiency")
plt.ylim(0,1.0)
plt.legend()
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()
