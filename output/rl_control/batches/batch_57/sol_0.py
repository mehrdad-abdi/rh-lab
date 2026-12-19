def amicable_numbers_sum(n):
    def sum_divisors(num):
        divisors = [1]
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                divisors.append(i)
                if i != num // i:
                    divisors.append(num // i)
        return sum(divisors)

    amicable_sum = 0
    for i in range(1, n + 1):
        if i == sum_divisors(sum_divisors(i)):
            amicable_sum += i
    return amicable_sum
