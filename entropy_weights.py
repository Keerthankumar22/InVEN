import numpy as np

def entropy_based_weights(latency, cost, success_prob, eps=1e-8):
    """
    Compute adaptive weights (w1, w2, w3) based on normalized metrics.
    Inputs can be scalars or short moving averages.
    Returns weights (w1 for success, w2 for latency, w3 for cost) and entropy H.
    """
    # Normalize metrics to (0,1) form (simple normalization)
    m_latency = float(latency) / (abs(float(latency)) + eps)
    m_cost    = float(cost) / (abs(float(cost)) + eps)
    m_succ    = float(success_prob) / (abs(float(success_prob)) + eps)

    vec = np.array([m_succ, m_latency, m_cost], dtype=float)
    # form probability-like vector
    denom = np.sum(vec) + eps
    p = vec / denom

    # entropy (Shannon)
    H = -np.sum(p * np.log(p + eps))

    # adaptive weight: boost less-dominant metrics (1 - p_i)
    inv = (1.0 - p)
    w = inv / (np.sum(inv) + eps)
    w1, w2, w3 = float(w[0]), float(w[1]), float(w[2])
    return w1, w2, w3, float(H)
