import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    sum=0
    n=len(x)
    for i in range(n):
        sum+=x[i]*y[i];
    return sum