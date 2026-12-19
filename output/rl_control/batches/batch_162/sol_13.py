def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        total_sum = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total_sum += i
                if i != n // i:
                    total_sum += n // i
        return total_sum

    sum_of_amicables = 0
    for num in range(2, limit + 1):
        if sum_of_divisors(num) != num:
            other_num = sum_of_divisors(num)
            if sum_of_divisors(other_num) == num and other_num != num:
                sum_of_amicables += num + other_num
    return sum_of_amicables

# Test cases
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
