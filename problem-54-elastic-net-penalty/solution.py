import numpy as np
from numpy.typing import ArrayLike


def solve(w: ArrayLike, l1: float, l2: float) -> float:
    """
    Compute the elastic-net penalty of a weight vector: an L1 term with strength `l1` plus
    an L2 term with strength `l2`, where the L2 term carries a factor 1/2.

    Returns:
        A non-negative float l_1sum _j|w_j|+1/2 l_2sum _j w_j^2.
    """
    l1_penalty = l1*sum(abs(x) for x in w)
    l2_penalty = 0.5*l2*sum(x**2 for x in w)
    return l1_penalty+l2_penalty
