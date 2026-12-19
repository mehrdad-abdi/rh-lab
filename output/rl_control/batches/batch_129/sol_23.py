def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        total = 1
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                total += i
                if i != num // i:
                    total += num // i
        return total

    amicable_pairs = []
    for num in range(1, n + 1):
        sum_div = sum_of_divisors(num)
        if sum_div != num and sum_of_divisors(sum_div) == num:
            amicable_pairs.append((num, sum_div))

    return sum(a + b for a, b in amicable_pairs)

# Test cases
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
