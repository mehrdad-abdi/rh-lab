def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        total = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i != n // i:
                    total += n // i
        return total
    
    amicable_pairs = []
    for num in range(2, limit + 1):
        sum1 = sum_of_divisors(num)
        if sum1 > num and sum_of_divisors(sum1) == num:
            amicable_pairs.append((num, sum1))
    
    return sum(num + sum1 for num, sum1 in amicable_pairs)

# Test cases
print(amicable_numbers_sum(999))  # Output: 504
print(amicable_numbers_sum(9999)) # Output: 31626
print(amicable_numbers_sum(99))   # Output: 0
