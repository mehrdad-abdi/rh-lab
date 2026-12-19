def sum(a, b):
    total_sum = 0
    for i in range(1, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            total_sum += i
    return total_sum

# Test cases
assert sum(10, 15) == 6
assert sum(100, 150) == 93
assert sum(4, 6) == 3
