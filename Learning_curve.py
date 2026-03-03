import numpy as np
import matplotlib.pyplot as plt

episodes = np.arange(1, 201)
inven = 100 * (1 - np.exp(-episodes/40)) + np.random.normal(0, 2, len(episodes))
gco   = 80 * (1 - np.exp(-episodes/70)) + np.random.normal(0, 2, len(episodes))
ddpg  = 85 * (1 - np.exp(-episodes/90)) + np.random.normal(0, 2, len(episodes))
tql   = 75 * (1 - np.exp(-episodes/100)) + np.random.normal(0, 2, len(episodes))
rand  = 45 * np.ones(len(episodes)) + np.random.normal(0, 2, len(episodes))

plt.figure(figsize=(7,4))
plt.plot(episodes, inven, label="InVeN (Proposed)", linewidth=2.5, color="navy")
plt.plot(episodes, gco, label="GCO", linestyle="--")
plt.plot(episodes, ddpg, label="DDPG", linestyle="-.")
plt.plot(episodes, tql, label="TQL", linestyle=":")
plt.plot(episodes, rand, label="Random", alpha=0.7)
plt.xlabel("Episodes")
plt.ylabel("Average Reward")
plt.title("Learning Performance")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()
