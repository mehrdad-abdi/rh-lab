def count_divisors(n):
    divisor_count = 0
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            if i == n // i:
                divisor_count += 1
            else:
                divisor_count += 2
    return divisor_count % 2 == 0
