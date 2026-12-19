def count_divisors(number):
    if number <= 0:
        return False
    count = 0
    for i in range(1, int(number**0.5) + 1):
        if number % i == 0:
            count += 2
            if i != number // i:
                count += 1
    return count % 2 == 0
