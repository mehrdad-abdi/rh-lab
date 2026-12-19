def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        return sum([i for i in range(1, num) if num % i == 0])

    amicable_sum = 0
    for i in range(1, n+1):
        j = sum_of_divisors(i)
        if i != j and sum_of_divisors(j) == i:
            amicable_sum += i + j
    return amicable_sum
