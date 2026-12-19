def sum(a, b):
    def divisors(n):
        """Return a list of all divisors of n."""
        divs = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                divs.append(i)
                if i != n // i:
                    divs.append(n // i)
        return sorted(divs)
    
    divs_a = divisors(a)
    divs_b = divisors(b)
    common_divs = set(divs_a) & set(divs_b)
    return sum(common_divs)
