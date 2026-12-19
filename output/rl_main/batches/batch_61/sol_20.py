def is_amicable(a, b):
    sum_a = sum(i for i in range(1, a) if a % i == 0)
    sum_b = sum(i for i in range(1, b) if b % i == 0)
    return sum_a == b and sum_b != a

def amicable_numbers_sum(n):
    total_sum = 0
    for a in range(1, n+1):
        for b in range(a+1, n+1):
            if is_amicable(a, b):
                total_sum += a + b
    return total_sum
