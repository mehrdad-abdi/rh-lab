def sum(n1, n2):
    def divisors(num):
        divs = []
        for i in range(1, int(num**0.5) + 1):
            if num % i == 0:
                divs.append(i)
                if i != num // i:
                    divs.append(num // i)
        return divs
    
    common_divs = set(divisors(n1)).intersection(divisors(n2))
    return sum(common_divs)

# Check function with provided data points
assert sum(10, 15) == 6
assert sum(100, 150) == 93
assert sum(4, 6) == 3
