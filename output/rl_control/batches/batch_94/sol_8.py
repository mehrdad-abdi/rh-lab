def sum(n1, n2):
    def common_divisors(x, y):
        divisors = []
        for i in range(1, min(x, y) + 1):
            if x % i == 0 and y % i == 0:
                divisors.append(i)
        return divisors

    common_divs = common_divisors(n1, n2)
    return sum(common_divs)

# Test cases
assert sum(10, 15) == 6
assert sum(100, 150) == 93
assert sum(4, 6) == 3
