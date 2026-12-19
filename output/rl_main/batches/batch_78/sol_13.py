def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        total = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i != n // i:
                    total += n // i
        return total

    sum_total = 0
    for num in range(1, limit + 1):
        sum_div = sum_of_divisors(num)
        if num != sum_div and sum_div != num:
            if num == sum_div:
                sum_total += num
            else:
                sum_total += num + sum_div
    return sum_total
