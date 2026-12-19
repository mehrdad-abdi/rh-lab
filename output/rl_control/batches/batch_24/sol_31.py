def amicable_numbers_sum(n):
    def sum_of_divisors(x):
        total = 1
        for i in range(2, int(x**0.5) + 1):
            if x % i == 0:
                total += i
                if i != x // i:
                    total += x // i
        return total

    amicable_numbers = []
    for i in range(1, n + 1):
        if sum_of_divisors(i) != i:
            for j in range(i + 1, n + 1):
                if sum_of_divisors(j) == i:
                    amicable_numbers.append(i)
                    break
    return sum(amicable_numbers)
