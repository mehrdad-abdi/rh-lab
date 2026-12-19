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
        if sum_of_divisors(num) != num:
            other = sum_of_divisors(sum_of_divisors(num))
            if other == num:
                sum_amicable += num
    return sum_amicable

# Test cases
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
