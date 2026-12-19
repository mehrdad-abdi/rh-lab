def sum(n1, n2):
    def divisors(num):
        result = []
        for i in range(1, int(num**0.5) + 1):
            if num % i == 0:
                result.append(i)
                if i != num // i:
                    result.append(num // i)
        return result
    
    common_divisors = set(divisors(n1)).intersection(divisors(n2))
    return sum(common_divisors)

assert sum(10,15) == 6
assert sum(100,150) == 93
assert sum(4,6) == 3
