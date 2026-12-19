def perfect_squares(a, b):
    result = []
    for num in range(a, b+1):
        if num**0.5 == int(num**0.5):
            result.append(num)
    return result
