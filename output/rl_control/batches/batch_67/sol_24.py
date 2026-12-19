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
    common_divs = set(divisors(a)).intersection(divisors(b))

    # Calculate the sum of common divisors
    return sum(common_divs)
