def is_amicable(a, b):
    sum_a = sum(i for i in range(1, a) if a % i == 0)
    sum_b = sum(i for i in range(1, b) if b % i == 0)
    return sum_a == b and sum_b != a

def amicable_numbers_sum(n):
    total_sum = 0
    for num in range(1, n+1):
        if is_amicable(num, num + 1):
            total_sum += num
    return total_sum
