def sum(num1, num2):
    # Find common divisors
    common_divisors = set()
    for i in range(1, min(num1, num2) + 1):
        if num1 % i == 0 and num2 % i == 0:
            common_divisors.add(i)
    
    # Calculate sum of common divisors
    sum_common_divisors = sum(common_divisors)
    return sum_common_divisors
