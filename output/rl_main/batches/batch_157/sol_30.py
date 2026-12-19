def perfect_squares(start, end):
    result = []
    for num in range(start, end + 1):
        if int(num**0.5)**2 == num:
            result.append(num)
    return result
