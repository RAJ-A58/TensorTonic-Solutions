import numpy as np

def dot_product(a: list, b:list) -> float:
    n=len(a)
    sum=0.0
    for i in range(n):
        sum+=a[i]*b[i]
    return sum

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    dot=dot_product(a,b)
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))

    if norm_a==0 or norm_b==0:
        return 0.0
    return dot/(norm_a*norm_b)