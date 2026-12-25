import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    ans=sum(abs(xi-yi) for xi,yi in zip(x,y))
    
    return ans