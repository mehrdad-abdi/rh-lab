def amicable_numbers_sum(n):
    def sum_of_divisors(x):
        divisors_sum = 1  # Start with 1 because 1 is always a divisor
        for i in range(2, int(x**0.5) + 1):
            if x % i == 0:
                divisors_sum += i
                if i != x // i:
                    divisors_sum += x // i
        return divisors_sum

    amicable_sum = 0
    for num in range(1, n + 1):
        if sum_of_divisors(num) != num:
            partner = sum_of_divisors(num)
            if sum_of_divisors(partner) == num:
                amicable_sum += num + partner
    return amicable_sum
