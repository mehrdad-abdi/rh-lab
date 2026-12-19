def count_divisors(n):
    divisors = [i for i in range(1, int(n**0.5) + 1) if n % i == 0]
    return len(divisors) % 2 == 0
