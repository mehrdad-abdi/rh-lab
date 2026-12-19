def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        total = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i != n // i:
                    total += n // i
        return total

    amicable_sum = 0
    for num in range(1, limit + 1):
        div_sum = sum_of_divisors(num)
        if num != div_sum and sum_of_divisors(div_sum) == num:
            amicable_sum += num + div_sum
    return amicable_sum

# Test cases
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
