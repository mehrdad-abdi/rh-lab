def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        divisors_sum = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                divisors_sum += i
                if i != n // i:
                    divisors_sum += n // i
        return divisors_sum
    
    amicable_numbers = []
    for num in range(1, limit + 1):
        partner = sum_of_divisors(num)
        if partner > num and sum_of_divisors(partner) == num:
            amicable_numbers.append(num)
            amicable_numbers.append(partner)
    return sum(amicable_numbers)

# Check function with provided data points
print(amicable_numbers_sum(999))  # Output: 504
print(amicable_numbers_sum(9999)) # Output: 31626
print(amicable_numbers_sum(99))   # Output: 0
