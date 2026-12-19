def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        total = 1
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                total += i
                if i != num // i:
                    total += num // i
        return total

    sum_amicable = 0
    for num in range(1, n + 1):
        a = num
        b = sum_of_divisors(a)
        if a != b and sum_of_divisors(b) == a:
            sum_amicable += a + b
    return sum_amicable

# Test cases
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
