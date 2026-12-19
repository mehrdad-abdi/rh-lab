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
    common_divs = [num for num in a_divs if num in b_divs]
    
    return sum(common_divs)

# Test cases
assert sum(10,15) == 6
assert sum(100,150) == 93
assert sum(4,6) == 3
