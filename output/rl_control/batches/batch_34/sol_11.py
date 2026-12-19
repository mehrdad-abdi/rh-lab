def sum(a, b):
    divisors_a = set()
    divisors_b = set()
    
    # Find divisors of a
    for i in range(1, a + 1):
        if a % i == 0:
            divisors_a.add(i)
    
    # Find divisors of b
    for i in range(1, b + 1):
        if b % i == 0:
            divisors_b.add(i)
    
    # Find common divisors
    common_divisors = divisors_a & divisors_b
    
    # Calculate the sum of common divisors
    return sum(common_divisors)
