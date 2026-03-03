import numpy as np
import matplotlib.pyplot as plt

vehicles = np.arange(20, 120, 20)

# Synthetic energy consumption (lower is better)
inven = 1.8 - 0.01*np.log(vehicles) + np.random.normal(0,0.05,len(vehicles))
gco   = 2.2 - 0.009*np.log(vehicles) + np.random.normal(0,0.05,len(vehicles))
ddpg  = 2.0 - 0.008*np.log(vehicles) + np.random.normal(0,0.05,len(vehicles))
tql   = 2.5 - 0.007*np.log(vehicles) + np.random.normal(0,0.05,len(vehicles))
rand  = 3.0 - 0.005*np.log(vehicles) + np.random.normal(0,0.05,len(vehicles))

plt.figure(figsize=(7,4))
plt.plot(vehicles, inven, 'o-', label="InVeN (Proposed)", linewidth=2.5)
plt.plot(vehicles, gco, 's--', label="GCO")
plt.plot(vehicles, ddpg, 'd-.', label="DDPG")
plt.plot(vehicles, tql, 'x:', label="TQL")
plt.plot(vehicles, rand, '^-', label="Random", alpha=0.7)

plt.xlabel("Number of Vehicles")
plt.ylabel("Average Energy Consumption (J)")
plt.title("Energy Efficiency Comparison")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()
