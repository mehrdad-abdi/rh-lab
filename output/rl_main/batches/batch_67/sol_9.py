def perfect_squares(a, b):
    result = []
    for num in range(a, b + 1):
        if int(num**0.5)**2 == num:
            result.append(num)
    return result
