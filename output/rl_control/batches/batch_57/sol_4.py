def amicable_numbers_sum(limit):
    def get_divisors(n):
        divisors = set([1])
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                divisors.add(i)
                divisors.add(n // i)
        return divisors

    amicable_sum = 0
    for i in range(2, limit + 1):
        divisors_i = get_divisors(i)
        divisors_j = get_divisors(divisors_i)
        if i == sum(divisors_j) and i != sum(divisors_i):
            amicable_sum += i
    return amicable_sum
