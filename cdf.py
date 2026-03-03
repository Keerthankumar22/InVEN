import numpy as np
import matplotlib.pyplot as plt

# Generate synthetic latency samples (InVeN best, lowest mean)
lat_inven = np.random.normal(40, 5, 500)
lat_gco   = np.random.normal(55, 6, 500)
lat_ddpg  = np.random.normal(50, 7, 500)
lat_tql   = np.random.normal(60, 8, 500)
lat_rand  = np.random.normal(75, 10, 500)

# Function to compute CDF
def cdf(data):
    return np.sort(data), np.arange(1, len(data)+1)/len(data)

# Plot CDFs
plt.figure(figsize=(7,4))
for lat, lbl, color in [
    (lat_inven, "InVeN (Proposed)", "navy"),
    (lat_gco, "GCO", "orange"),
    (lat_ddpg, "DDPG", "green"),
    (lat_tql, "TQL", "red"),
    (lat_rand, "Random", "purple")]:
    x, y = cdf(lat)
    plt.plot(x, y, label=lbl, linewidth=2.0 if "InVeN" in lbl else 1.5, color=color)

plt.xlabel("Task Latency (ms)")
plt.ylabel("CDF")
plt.title("CDF of Task Latency")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()
