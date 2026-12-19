def sum(n1, n2):
    def divisors(num):
        divs = []
        for i in range(1, int(num**0.5) + 1):
            if num % i == 0:
                divs.append(i)
                if i != num // i:
                    divs.append(num // i)
        return divs

    divs_n1 = divisors(n1)
    divs_n2 = divisors(n2)
    common_divs = set(divs_n1) & set(divs_n2)
    return sum(common_divs)

# Test cases
assert sum(10, 15) == 6
assert sum(100, 150) == 93
assert sum(4, 6) == 3
