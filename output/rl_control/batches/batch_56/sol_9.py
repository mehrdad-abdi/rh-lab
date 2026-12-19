def sum(n1, n2):
    common_divisors = [i for i in range(1, min(n1, n2) + 1) if n1 % i == 0 and n2 % i == 0]
    return sum(common_divisors)
