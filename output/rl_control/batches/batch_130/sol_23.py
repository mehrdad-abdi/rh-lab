def sum(a, b):
    def divisors(n):
        result = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                result.append(i)
                if i != n // i:
                    result.append(n // i)
        return result
    
    common_divisors = set(divisors(a)).intersection(set(divisors(b)))
    return sum(common_divisors)

# Test cases
assert sum(10,15) == 6
assert sum(100,150) == 93
assert sum(4,6) == 3
