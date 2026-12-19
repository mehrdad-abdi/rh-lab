def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        total_sum = 1
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                total_sum += i
                if i != num // i:
                    total_sum += num // i
        return total_sum
    
    amicable_numbers = []
    for num in range(2, n + 1):
        partner = sum_of_divisors(num)
        if partner > num and sum_of_divisors(partner) == num:
            amicable_numbers.append(num)
    
    return sum(amicable_numbers)

# Test cases
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
