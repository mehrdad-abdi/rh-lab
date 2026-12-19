def sum(a, b):
    def divisors(n):
        return [i for i in range(1, n + 1) if n % i == 0]
    
    div_a = divisors(a)
    div_b = divisors(b)
    common_divisors = set(div_a) & set(div_b)
    return sum(common_divisors)
