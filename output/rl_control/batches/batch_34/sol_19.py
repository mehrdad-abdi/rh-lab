def perfect_squares(lower_bound, upper_bound):
    return [i**2 for i in range(1, int(upper_bound**0.5) + 1) if lower_bound <= i**2 <= upper_bound]
