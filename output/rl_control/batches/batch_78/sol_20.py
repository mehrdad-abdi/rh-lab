def sum(n1, n2):
    common_divisors = []
    min_value = min(n1, n2)
    
    for i in range(1, min_value + 1):
        if n1 % i == 0 and n2 % i == 0:
            common_divisors.append(i)
    
    return sum(common_divisors)
