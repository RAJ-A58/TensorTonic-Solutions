import math

def euclidean_distance(x, y):
    # Ensure all values are treated as numbers (handles ints, floats, strings)
    # and convert to float for the calculation
    x_floats = [float(val) for val in x]
    y_floats = [float(val) for val in y]
    
    # Calculate the sum of squared differences
    sum_sq_diff = sum((xi - yi) ** 2 for xi, yi in zip(x_floats, y_floats))
    
    # math.sqrt() returns a float, but we cast for clarity
    return float(math.sqrt(sum_sq_diff))