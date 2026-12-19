def sum(a, b):
    def gcd(x, y):
        while y:
            x, y = y, x % y
        return x
    
    common_divisors = 1
    for i in range(1, gcd(a, b) + 1):
        if a % i == 0 and b % i == 0:
            common_divisors += i
    return common_divisors
