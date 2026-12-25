import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    # Write code here
    sumval=0.0
    A=np.array(A)
    n=A.shape[0]
    m=A.shape[1]

    n=min(n,m)

    for i in range(n):
        sumval+=A[i][i]

    return sumval