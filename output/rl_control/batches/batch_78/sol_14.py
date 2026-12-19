def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        total = 1
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                total += i
                if i != num // i:
                    total += num // i
        return total
    
    def is_amicable(num):
        return sum_of_divisors(num) != num and sum_of_divisors(sum_of_divisors(num)) == num
    
    sum_amicables = 0
    for num in range(1, n + 1):
        if is_amicable(num):
            sum_amicables += num
    return sum_amicables

# Check function
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
