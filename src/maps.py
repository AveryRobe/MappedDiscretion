import numpy as np

def logistic_map(state: np.ndarray, r: float) -> np.ndarray:
    x = state[0]
    x_next = r * x * (1 -x)
    return np.array([x_next], dtype=float)
'''
state : np.ndarray
    current 1d state array of shape (1, ) with x_k in [0, 1]
r : float
    growth rate parameter

returns:
np.ndarray 
    next state array [x_{k+1}] of shape (1, )
'''
def tent_map(state: np.ndarray, mu: float) -> np.ndarray:
    x = state[0]
    x_next = mu * min(x, 1 - x)
    return np.array([x_next], dtype=float)

'''
state: np.ndarray
    current 1d state array of shape (1, ) with x_k in [0, 1]
mu: float
    heights/slope parameter (typically 0 <= mu <= 2)

returns:
np.ndarray
    next state array [x_{k+1}] of shape (1,)
'''

def henon_map(state: np.ndarray, a: float = 1.4, b: float = 0.3) -> np.ndarray:
    x, y = state[0], state[1]
    x_next = 1 - a * (x ** 2) + y
    y_next = b * x
    return np.array([x_next, y_next], dtype=float)

'''
state : np.ndarray
    current 2d state array [x_k, y_k] of shape (2,)
a : float, optional
    nonlinearity/ folding parameter (classical chaotic value a = 1.4)
b : float, optional
    contraction/dissipation parameter (classical chaotic value b = 0.3)

returns:
np.ndarray
    next state array [x_{k+1}, y_{k+1}] of shape (2,)
'''

