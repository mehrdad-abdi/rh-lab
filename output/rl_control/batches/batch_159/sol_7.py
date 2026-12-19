def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        divisors_sum = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                divisors_sum += i
                if i != n // i:
                    divisors_sum += n // i
        return divisors_sum
    
    amicable_pairs = []
    for num in range(2, limit + 1):
        sum_num = sum_of_divisors(num)
        if sum_num > num and sum_of_divisors(sum_num) == num:
            amicable_pairs.append((num, sum_num))
    
    return sum(num1 + num2 for num1, num2 in amicable_pairs)

# Test cases
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
