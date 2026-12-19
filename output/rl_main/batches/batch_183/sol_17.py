def perfect_squares(low, high):
    result = []
    for num in range(low, high + 1):
        if int(num**0.5)**2 == num:
            result.append(num)
    return result
