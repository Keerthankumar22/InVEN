# InVEN
# InVeN:Intelligent Mobility Aware Task Offloading and Resource Allocation in Vehicular Edge Network Using Q-Learning

This project provides a modular, minimal  Q-Learning  for vehicular edge computing with three-tier execution:
1) OBU (local), 2) RSU (edge), and 3) Fog Nodes (FN) selected by a Fog Controller (FC) running DQL.
It also integrates entropy-based adaptive weights for the multi-objective reward (success, latency, cost).

## Files
- `config.py` — global parameters and hyperparameters.
- `tasks.py` — task model and generator.
- `objectives.py` — delay, success, and cost utilities.
- `vehicular_env.py` — vehicles, RSUs, FNs, channel and feasibility + state construction.
- `dqnet.py` — dueling DQN model.
- `replay.py` — replay buffer.
- `entropy_weights.py` — adaptive weights via entropy-based scheme.
- `controller.py` — Fog DQL agent (action selection, learning, reward).
- `train_fc.py` — training loop (OBU -> RSU -> FC (DQL) on FNs).
- `infer_fc.py` — inference-only path using a trained model.

## Deatiled Explnation of Each File

# 🚗 Vehicular Task Offloading Framework with QL + Entropy Weights  

This project implements a **vehicular edge computing (VEC) framework** for task offloading and resource allocation.  
Tasks are generated at **OBUs (On-Board Units)**, processed at **RSUs (Road Side Units)** if feasible, and otherwise offloaded to a **Fog Controller (FC)**.  

The Fog Controller employs a ** Q-Learning (QL) agent** enhanced with **entropy-based adaptive weights** to decide which Fog Node (FN) should process the task.  

The framework supports **training** and **inference** modes, allowing evaluation of delay, energy, and success metrics under realistic vehicular conditions.  

---

## 📂 Project Structure  

### `config.py`  
Holds **global parameters and hyperparameters**, including:  
- Number of vehicles, RSUs, and Fog Nodes  
- Bandwidth, transmission power, computation rates  
- DQL parameters (learning rate, gamma, epsilon decay, replay buffer size, etc.)  
- Training settings (episodes, steps, batch size)  

---

### `tasks.py`  
Defines the **Task model** and a **task generator**.  
- Each task has input size, CPU cycles, deadline, and priority.  
- Generates synthetic workloads for vehicles.  
- Provides task distributions for experiments.  

---

### `objectives.py`  
Implements utility functions to compute **performance metrics**:  
- **Delay**: Communication + computation latency  
- **Energy cost**: Transmission + processing energy  
- **Success check**: Whether task meets deadline and resource constraints  
- Aggregates into reward signals for the DQL agent  

---

### `vehicular_env.py`  
Defines the **environment simulation**, including:  
- Vehicles (OBUs), RSUs, and Fog Nodes (FNs)  
- V2X channel model with transmission rate and link feasibility checks  
- Task offloading feasibility (local, RSU, or Fog)  
- Constructs **state representation** for the DQL agent (queues, load, bandwidth, weights, etc.)  

---

### `dqnet.py`  
Implements the **Dueling Deep Q-Network (DQN)**:  
- Feature extractor layers  
- Separate **value** and **advantage** streams  
- Outputs Q-values for each possible FN action  
- Supports target network updates for stable training  

---

### `replay.py`  
Replay Buffer for **experience replay**:  
- Stores `(state, action, reward, next_state, done)` tuples  
- Supports random minibatch sampling  
- Ensures stable and decorrelated DQL training  

---

### `entropy_weights.py`  
Implements the **Entropy-based Adaptive Weighting Scheme**:  
- Computes dynamic weights for delay, energy, and success objectives  
- Higher entropy → more balanced weighting  
- Provides weights `(w1, w2, w3)` used in reward calculation  

---

### `controller.py`  
Defines the **Fog Controller’s DQL Agent**:  
- Chooses target Fog Node for offloading  
- Interacts with replay buffer and Q-network  
- Computes **reward function** using entropy-based weights  
- Updates policy through minibatch training  

---

### `train_fc.py`  
Implements the **training loop**:  
1. Vehicles generate tasks (`tasks.py`)  
2. RSUs check feasibility (`vehicular_env.py`)  
3. If failed, tasks are offloaded to the FC  
4. The **QL agent (`controller.py`)** selects Fog Node  
5. Objectives computed (`objectives.py`)  
6. Experience stored and network updated  
7. Logs performance across episodes  

---

### `infer_fc.py`  
Runs **inference using a trained model**:  
- Loads trained DQL weights  
- Executes OBU → RSU → FC pipeline  
- Evaluates average delay, energy, and success rate on unseen workloads  
- No training updates performed  

---

## ⚙️ Execution  

### Training  
```bash
python train_fc.py



## Quick Start
```bash
# create virtual environment and install dependencies (if needed)
python -m venv .venv && . .venv/bin/activate
pip install torch numpy

# Train
python train_fc.py

# Inference
python infer_fc.py
