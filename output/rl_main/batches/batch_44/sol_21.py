def sum(x, y):
    total_sum = 0
    for i in range(1, min(x, y) + 1):
        if x % i == 0 and y % i == 0:
            total_sum += i
    return total_sum
