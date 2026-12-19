def amicable_numbers_sum(max_number):
    def sum_of_divisors(n):
        total = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i != n // i:
                    total += n // i
        return total
    
    amicable_numbers = set()
    for num in range(1, max_number + 1):
        friend = sum_of_divisors(num)
        if friend > num and sum_of_divisors(friend) == num:
            amicable_numbers.add(num)
            amicable_numbers.add(friend)
    
    return sum(amicable_numbers)

# Check function with provided data points
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
