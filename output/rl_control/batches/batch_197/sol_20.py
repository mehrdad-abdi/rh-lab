def sum(num1, num2):
    sum_divisors = 0
    min_num = min(num1, num2)
    for i in range(1, min_num + 1):
        if num1 % i == 0 and num2 % i == 0:
            sum_divisors += i
    return sum_divisors

# Test cases
assert sum(10,15) == 6
assert sum(100,150) == 93
assert sum(4,6) == 3
