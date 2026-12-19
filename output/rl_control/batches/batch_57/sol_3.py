def amicable_numbers_sum(n):
    def proper_divisors(n):
        divisors = set()
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                divisors.add(i)
                divisors.add(n // i)
        return divisors

    total_sum = 0
    for num in range(1, n + 1):
        divs = proper_divisors(num)
        if num == sum(divs) and num != sum(divs) // 2:
            total_sum += num
    return total_sum
