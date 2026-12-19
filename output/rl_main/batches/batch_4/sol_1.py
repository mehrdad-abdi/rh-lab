def perfect_squares(low, high):
    return [i**2 for i in range(1, int(high**0.5) + 1) if low <= i**2 <= high]
