def sum(a, b):
    def common_divisors(n):
        divisors = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                divisors.append(i)
                if i != n // i:
                    divisors.append(n // i)
        return divisors
    
    divisors_a = common_divisors(a)
    divisors_b = common_divisors(b)
    common_divs = set(divisors_a) & set(divisors_b)
    return sum(common_divs)

# Test cases
assert sum(10,15) == 6
assert sum(100,150) == 93
assert sum(4,6) == 3
