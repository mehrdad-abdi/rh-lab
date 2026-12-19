def count_divisors(num):
    divisor_count = 0
    for i in range(1, int(num**0.5) + 1):
        if num % i == 0:
            divisor_count += 1
            if i != num // i:
                divisor_count += 1
    return divisor_count % 2 == 0
