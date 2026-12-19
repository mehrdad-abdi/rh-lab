def sum(a, b):
    def gcd(a, b):
        while b != 0:
            a, b = b, a % b
        return a

    def divisors(n):
        return [i for i in range(1, n+1) if n % i == 0]

    common_divisors = set(divisors(a)).intersection(divisors(b))
    return sum(common_divisors)
