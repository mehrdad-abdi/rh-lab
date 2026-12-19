def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        divisors_sum = 1
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                divisors_sum += i
                if i != num // i:
                    divisors_sum += num // i
        return divisors_sum
    
    amicable_pairs = []
    for num in range(1, n + 1):
        div_sum = sum_of_divisors(num)
        if div_sum > num and sum_of_divisors(div_sum) == num:
            amicable_pairs.append((num, div_sum))
    
    return sum(num1 + num2 for num1, num2 in amicable_pairs)

# Test cases
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
