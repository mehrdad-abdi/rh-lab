def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        total = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i != n // i:
                    total += n // i
        return total

    amicable_numbers = []
    for num in range(1, limit + 1):
        sum_num = sum_of_divisors(num)
        if num != sum_num and sum_of_divisors(sum_num) == num:
            amicable_numbers.append(num)

    return sum(amicable_numbers)
