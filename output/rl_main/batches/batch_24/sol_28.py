def amicable_numbers_sum(n):
    def find_divisors(num):
        return sum([i for i in range(1, int(num ** 0.5) + 1) if num % i == 0])
    
    sum_divisors = sum(find_divisors(i) for i in range(1, n + 1))
    amicable_numbers = [i for i in range(1, n + 1) if i != find_divisors(i) and find_divisors(i) == sum_divisors(i)]
    return sum(amicable_numbers)
