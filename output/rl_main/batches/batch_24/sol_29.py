def amicable_numbers_sum(n):
    def sum_of_divisors(x):
        divisors_sum = 1
        for i in range(2, int(x**0.5) + 1):
            if x % i == 0:
                divisors_sum += i
                if i != x // i:
                    divisors_sum += x // i
        return divisors_sum

    total_sum = 0
    for i in range(1, n):
        if sum_of_divisors(i) == i:
            total_sum += i
    return total_sum
