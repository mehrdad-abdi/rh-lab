def perfect_squares(low, high):
    result = []
    for num in range(low, high + 1):
        if num**0.5 == int(num**0.5):
            result.append(num)
    return result
