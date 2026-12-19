def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        total = 1
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                total += i
                if i != num // i:
                    total += num // i
        return total

    amicable_sum = 0
    for num in range(1, n + 1):
        friend_num = sum_of_divisors(num)
        if num != friend_num and sum_of_divisors(friend_num) == num:
            amicable_sum += num + friend_num
    return amicable_sum

# Check function with provided data points
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
