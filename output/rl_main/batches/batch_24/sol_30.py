def amicable_numbers_sum(n):
    def proper_divisors_sum(num):
        divisors_sum = 0
        for i in range(1, int(num**0.5) + 1):
            if num % i == 0:
                divisors_sum += i
                if i != num // i:
                    divisors_sum += num // i
        return divisors_sum

    sum_of_amicable_numbers = 0
    for i in range(1, n + 1):
        sum_i = proper_divisors_sum(i)
        if sum_i > i and sum_i == proper_divisors_sum(sum_i):
            sum_of_amicable_numbers += i
    return sum_of_amicable_numbers
