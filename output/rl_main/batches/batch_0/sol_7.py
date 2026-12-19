def sum(n1, n2):
    return sum(set(divisors(n1)) & set(divisors(n2)))
