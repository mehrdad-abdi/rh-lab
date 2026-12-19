def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        divisors_sum = 1
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                divisors_sum += i
                if i != num // i:
                    divisors_sum += num // i
        return divisors_sum
    
    amicable_pairs = []
    for a in range(1, n + 1):
        b = sum_of_divisors(a)
        if a != b and a == sum_of_divisors(b):
            amicable_pairs.append(a)
    
    return sum(amicable_pairs)
