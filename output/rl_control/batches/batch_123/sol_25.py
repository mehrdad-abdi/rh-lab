def sum(a, b):
    def divisors(n):
        """Return a list of all divisors of n."""
        divs = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                divs.append(i)
                if i != n // i:
                    divs.append(n // i)
        return divs

    # Find common divisors
    common_divs = set(divisors(a)).intersection(set(divisors(b)))
    return sum(common_divs)

# Check function with provided data points
assert sum(10, 15) == 6
assert sum(100, 150) == 93
assert sum(4, 6) == 3
