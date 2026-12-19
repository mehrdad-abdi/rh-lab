def perfect_squares(low, high):
    result = []
    for i in range(int(low**0.5) + 1, int(high**0.5) + 1):
        square = i * i
        if low <= square <= high:
            result.append(square)
    return result
