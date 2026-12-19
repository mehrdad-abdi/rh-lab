def amicable_numbers_sum(n):
    def proper_divisors(num):
        divisors = []
        for i in range(1, int(num**0.5) + 1):
            if num % i == 0:
                divisors.append(i)
                if i != num // i:
                    divisors.append(num // i)
        return divisors

    amicable_sum = 0
    for i in range(2, n):
        j = sum(proper_divisors(i))
        if i != j and sum(proper_divisors(j)) == i:
            amicable_sum += i + j
    return amicable_sum
