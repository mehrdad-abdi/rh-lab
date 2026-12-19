def count_divisors(num):
    if num < 2:
        return False
    count = 0
    for i in range(1, int(num**0.5) + 1):
        if num % i == 0:
            count += 1
            if i != num // i:
                count += 1
    return count % 2 == 0
