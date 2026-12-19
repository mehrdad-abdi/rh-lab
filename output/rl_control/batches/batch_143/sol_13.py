def sum(num1, num2):
    def divisors(n):
        """Helper function to find all divisors of a number."""
        divs = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                divs.append(i)
                if i != n // i:
                    divs.append(n // i)
        return divs
    
    divs1 = divisors(num1)
    divs2 = divisors(num2)
    common_divs = set(divs1).intersection(divs2)
    return sum(common_divs)

# Check function with provided data points
assert sum(10, 15) == 6
assert sum(100, 150) == 93
assert sum(4, 6) == 3
