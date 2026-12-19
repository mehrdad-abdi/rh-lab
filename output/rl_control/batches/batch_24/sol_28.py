def amicable_numbers_sum(n):
    def find_divisors(num):
        return sum([i for i in range(1, int(num ** 0.5) + 1) if num % i == 0])
    
    amicable_pairs = []
    for a in range(1, n + 1):
        b = find_divisors(a)
        if a != b and find_divisors(b) == a:
            amicable_pairs.append((a, b))
    
    return sum(sum(pair) for pair in amicable_pairs)
