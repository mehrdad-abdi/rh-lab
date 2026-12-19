def amicable_numbers_sum(max_num):
    def is_amicable(n):
        divisors_sum = sum([i for i in range(1, n) if n % i == 0])
        return divisors_sum != n and is_amicable(divisors_sum)

    return sum(n for n in range(1, max_num + 1) if is_amicable(n))
