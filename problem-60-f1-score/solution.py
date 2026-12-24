import numpy as np


def solve(precision: float, recall: float) -> float:
    """
    Compute the F1 score, the harmonic mean of precision and recall.

    Returns:
        A float in [0,1]. If precision and recall are both 0 return `0.0`.
    """
    if precision==0 and recall==0:
        return 0.0
    return 2*precision*recall/(precision+recall)
