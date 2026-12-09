from typing import Callable, Sequence, Union
import numpy as np

State = Union[float, Sequence[float], np.ndarray]

def iterate_map(
        map_func: Callable[..., np.ndarray], 
        x0: State, 
        n_steps: int, 
        transient: int = 0, 
        **params, 
) -> np.ndarray:

    ''' 
Iterate a discrete map: x_{k + 1} = f(x_k) from starting point x0

map_func: callable
    function taking current state as first argument and keyword parameters, returning the next state as a 1d numpy array (shape (1, ) or (2, ))
x0: float, sequence of floats, np,ndarray
    initial state (scalar for 1d maps and length2 sequence for 2d maps)
n_steps: int
    Number of post transient steps to record in the returned trajectory
transient: int, optional
    Number of initial iterations to discard before recording, default is 0
**params
    parameter values passed directly to 'map_func'

returns:
np.ndarray
    array of recorded states of shape (n_steps + 1, dim) where row 0 is the state immediately after the transient steps
'''

    if n_steps < 0 or transient <0:
        raise ValueError('n_steps and transient must be non negative')

    state = np.atleast_1d(np.asarray(x0, dtype=float))
    dim = state.shape[0]

    for _ in range(transient):
        state = np.atleast_1d(np.asarray(map_func(state, **params), dtype=float))

    trajectory = np.empty((n_steps + 1, dim), dtype=float)
    trajectory[0] = state

    for k in range(n_steps):
        state = np.atleast_1d(np.asarray(map_func(state, **params), dtype=float))
        trajectory[k + 1] = state

    return trajectory