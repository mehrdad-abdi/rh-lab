def sum(a, b):
    def gcd(x, y):
        while y:
            x, y = y, x % y
        return x

    def divisors(n):
        divs = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                divs.append(i)
                if i != n // i:
                    divs.append(n // i)
        return divs

    gcd_num = gcd(a, b)
    a_divs = divisors(a)
    b_divs = divisors(b)
    common_divs = set(a_divs) & set(b_divs)
    return sum(common_divs)
