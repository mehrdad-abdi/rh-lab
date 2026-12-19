def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        divisors = [1]
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                divisors.append(i)
                if i != num // i:
                    divisors.append(num // i)
        return sum(divisors)
    
    total_sum = 0
    for a in range(1, n + 1):
        b = sum_of_divisors(a)
        if a != b and a == sum_of_divisors(b):
            total_sum += a
    return total_sum
