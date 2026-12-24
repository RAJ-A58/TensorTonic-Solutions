def make_diagonal(v) -> np.ndarray:
    arr = np.asarray(v)
    n = arr.size
    out = np.zeros((n, n), dtype=arr.dtype)
    out.flat[::n + 1] = arr
    return out