def amicable_numbers_sum(n):
    def proper_divisors_sum(x):
        total = 1
        for i in range(2, int(x**0.5) + 1):
            if x % i == 0:
                total += i
                if i != x // i:
                    total += x // i
        return total
    
    sum_of_amicables = 0
    for a in range(1, n + 1):
        b = proper_divisors_sum(a)
        if a == b and a != b:
            sum_of_amicables += a
    return sum_of_amicables
