def amicable_numbers_sum(n):
    def sum_divisors(num):
        divisors_sum = 1  # 1 is always a divisor
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                divisors_sum += i
                if i != num // i:
                    divisors_sum += num // i
        return divisors_sum
    
    total_sum = 0
    for i in range(1, n + 1):
        if i == sum_divisors(sum_divisors(i)):
            total_sum += i
    return total_sum
