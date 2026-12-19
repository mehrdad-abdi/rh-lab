def amicable_numbers_sum(n):
    def sum_of_divisors(x):
        divisors = [1]
        for i in range(2, int(x**0.5) + 1):
            if x % i == 0:
                divisors.append(i)
                if i != x // i:
                    divisors.append(x // i)
        return sum(divisors)
    
    sum_amicable = 0
    for a in range(1, n + 1):
        b = sum_of_divisors(a)
        if a != b and a == sum_of_divisors(b):
            sum_amicable += a
    return sum_amicable
