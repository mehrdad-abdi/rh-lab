def amicable_numbers_sum(n):
    def find_divisors(num):
        divisors = set()
        for i in range(1, int(num**0.5) + 1):
            if num % i == 0:
                divisors.add(i)
                divisors.add(num // i)
        return divisors
    
    total_sum = 0
    for num in range(1, n + 1):
        div_sum = sum(find_divisors(num))
        if num != div_sum and find_divisors(div_sum) == {num}:
            total_sum += num + div_sum
    return total_sum
