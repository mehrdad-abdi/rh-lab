def sum_of_digits(numbers):
    total = 0
    for num in numbers:
        while num > 0:
            total += num % 10
            num //= 10
    return total
