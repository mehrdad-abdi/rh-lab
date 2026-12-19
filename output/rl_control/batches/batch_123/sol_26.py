def sum(n1, n2):
    common_divisors = set()
    for i in range(1, min(n1, n2) + 1):
        if n1 % i == 0 and n2 % i == 0:
            common_divisors.add(i)
    return sum(common_divisors)

assert sum(10,15) == 6
assert sum(100,150) == 93
assert sum(4,6) == 3
