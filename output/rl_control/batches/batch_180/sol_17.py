def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        total = 1
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                total += i
                if i != num // i:
                    total += num // i
        return total
    
    amicable_pairs = []
    for num in range(1, n + 1):
        other_number = sum_of_divisors(num)
        if num != other_number and sum_of_divisors(other_number) == num:
            amicable_pairs.append((num, other_number))
    
    return sum(sum_pair for _, pair in amicable_pairs)

# Test cases
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
