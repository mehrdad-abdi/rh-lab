def sum(n1, n2):
    total_sum = 0
    for i in range(1, min(n1, n2) + 1):
        if n1 % i == 0 and n2 % i == 0:
            total_sum += i
    return total_sum

# Check function with provided data points
assert sum(10,15) == 6
assert sum(100,150) == 93
assert sum(4,6) == 3
