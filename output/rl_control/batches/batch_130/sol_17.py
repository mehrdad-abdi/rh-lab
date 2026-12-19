def sum_of_common_divisors(num1, num2):
    total_sum = 0
    for divisor in range(1, min(num1, num2) + 1):
        if num1 % divisor == 0 and num2 % divisor == 0:
            total_sum += divisor
    return total_sum

# Test cases
assert sum_of_common_divisors(10, 15) == 6
assert sum_of_common_divisors(100, 150) == 93
assert sum_of_common_divisors(4, 6) == 3
