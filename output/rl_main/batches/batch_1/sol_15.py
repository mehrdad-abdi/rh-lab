def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        return sum([i for i in range(1, num) if num % i == 0])
    
    def is_amicable(num):
        return num == sum_of_divisors(sum_of_divisors(num))
    
    return sum(num for num in range(1, n) if is_amicable(num))
