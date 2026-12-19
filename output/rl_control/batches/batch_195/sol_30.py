def amicable_numbers_sum(limit):
    def sum_of_proper_divisors(n):
        total = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i != n // i:
                    total += n // i
        return total

    amicable_pairs = []
    for num in range(1, limit + 1):
        partner = sum_of_proper_divisors(num)
        if partner > num and sum_of_proper_divisors(partner) == num:
            amicable_pairs.append((num, partner))
    
    return sum(num + partner for num, partner in amicable_pairs)

# Check function with provided data points
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
