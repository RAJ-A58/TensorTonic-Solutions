import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A=np.array(A)
    n=A.shape[0]
    m=A.shape[1]

    result =np.zeros((m,n),dtype=A.dtype)
    for i in range(n):
        for j in range(m):
            result[j][i]=A[i][j]
    return result