def count_divisors(n):
    count = 0
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            if i != n // i:
                count += 2
            else:
                count += 1
    return count % 2 == 0
