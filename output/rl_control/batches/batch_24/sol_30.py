def amicable_numbers_sum(max_num):
    amicable_sum = 0
    for num in range(1, max_num + 1):
        divisors = [1]
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                divisors.append(i)
                if i != num // i:
                    divisors.append(num // i)
        sum_divisors = sum(divisors)
        if sum_divisors != num and num == sum_divisors:
            amicable_sum += num
    return amicable_sum
