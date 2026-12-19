def amicable_numbers_sum(max_num):
    def sum_of_divisors(num):
        divisors_sum = 1
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                divisors_sum += i
                if i != num // i:
                    divisors_sum += num // i
        return divisors_sum

    sum_amicable = 0
    for num in range(1, max_num + 1):
        friend = sum_of_divisors(num)
        if num != friend and sum_of_divisors(friend) == num:
            sum_amicable += num + friend
    return sum_amicable
