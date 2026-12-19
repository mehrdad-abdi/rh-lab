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
        other = sum_of_divisors(num)
        if other > num and sum_of_divisors(other) == num:
            amicable_pairs.append((num, other))
    
    return sum(a + b for a, b in amicable_pairs)
