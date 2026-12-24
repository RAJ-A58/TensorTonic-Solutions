import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    n=len(v)
    a=np.zeros((n,n),dtype=np.asarray(v).dtype)
    for i in range(n):
        a[i][i]=v[i];
        
    return a