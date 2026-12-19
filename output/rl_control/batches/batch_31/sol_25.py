def count_divisors(n):
    count = 0
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            count += 2  # i and n//i are divisors
            if i != n // i:
                count += 1  # i is a unique divisor for perfect squares
    return count % 2 == 0
