def sum(x, y):
    total = 0
    for i in range(1, min(x, y) + 1):
        if x % i == 0 and y % i == 0:
            total += i
    return total
