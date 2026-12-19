def amicable_numbers_sum(limit):
    def get_divisors(n):
        return sum([i for i in range(1, int(n**0.5) + 1) if n % i == 0])
    
    sum_of_amicables = 0
    for num in range(1, limit + 1):
        sum_div = get_divisors(num)
        if sum_div > num and get_divisors(sum_div) == num:
            sum_of_amicables += num
    return sum_of_amicables

# Test cases
print(amicable_numbers_sum(999))  # Expected output: 504
print(amicable_numbers_sum(9999)) # Expected output: 31626
print(amicable_numbers_sum(99))    # Expected output: 0
