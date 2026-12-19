def sum(num1, num2):
    def divisors(n):
        """Return a list of all divisors of n."""
        divs = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                divs.append(i)
                if i != n // i:
                    divs.append(n // i)
        return divs

    common_divs = list(set(divisors(num1)) & set(divisors(num2)))
    return sum(common_divs)
