def amicable_numbers_sum(n):
    def sum_divisors(x):
        """Return the sum of the proper divisors of x."""
        divisors_sum = 1
        for i in range(2, int(x**0.5) + 1):
            if x % i == 0:
                divisors_sum += i
                if i != x // i:
                    divisors_sum += x // i
        return divisors_sum

    total_sum = 0
    for i in range(1, n + 1):
        j = sum_divisors(i)
        if i == j and i != 1:  # Avoiding the number itself and 1
            total_sum += i
    return total_sum
