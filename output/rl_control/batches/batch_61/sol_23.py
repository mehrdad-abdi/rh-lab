def amicable_numbers_sum(n):
    def sum_divisors(num):
        total = 1  # 1 is a divisor for all numbers
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                total += i
                if i != num // i:
                    total += num // i
        return total

    def is_amicable(a, b):
        return sum_divisors(a) == b and sum_divisors(b) == a

    amicable_sum = 0
    for num in range(1, n + 1):
        if is_amicable(num, sum_divisors(num)):
            amicable_sum += num
    return amicable_sum
