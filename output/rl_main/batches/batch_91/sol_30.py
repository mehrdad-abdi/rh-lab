def amicable_numbers_sum(n):
    def divisors_sum(num):
        total = 1
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                total += i
                if i != num // i:
                    total += num // i
        return total
    
    total_sum = 0
    for num in range(1, n + 1):
        if num == divisors_sum(divisors_sum(num)):
            total_sum += num
    return total_sum
