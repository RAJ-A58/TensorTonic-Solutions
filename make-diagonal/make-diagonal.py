import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    n=len(v)
    a=np.zeros((n,n),dtype=np.asarray(v).dtype)
    for i in range(n):
        for j in range(n):
            if i==j:
                a[i][j]=v[i]
    return a