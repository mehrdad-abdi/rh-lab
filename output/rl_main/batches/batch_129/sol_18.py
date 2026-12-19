def amicable_numbers_sum(n):
    def sum_of_divisors(x):
        total = 1
        for i in range(2, int(x**0.5) + 1):
            if x % i == 0:
                total += i
                if i != x // i:
                    total += x // i
        return total

    sum_div = sum(sum_of_divisors(i) for i in range(1, n + 1))
    amicable_sum = sum(i for i in range(1, n + 1) if sum_of_divisors(i) == i)
    return amicable_sum
