def amicable_numbers_sum(n):
    def sum_of_divisors(x):
        divisors_sum = 1
        for i in range(2, int(x**0.5) + 1):
            if x % i == 0:
                divisors_sum += i
                if i != x // i:
                    divisors_sum += x // i
        return divisors_sum

    amicable_numbers = set()
    for i in range(1, n):
        if sum_of_divisors(i) == i:
            for j in range(i + 1, n):
                if sum_of_divisors(j) == i:
                    amicable_numbers.update([i, j])
                    break

    return sum(amicable_numbers)
