def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        divisors_sum = 1
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                divisors_sum += i
                if i != num // i:
                    divisors_sum += num // i
        return divisors_sum

    amicable_sum = 0
    for num in range(2, n + 1):
        other_num = sum_of_divisors(num)
        if num != other_num and sum_of_divisors(other_num) == num:
            amicable_sum += num
    return amicable_sum
