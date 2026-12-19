def amicable_numbers_sum(n):
    sum_of_amicables = 0
    for a in range(1, n+1):
        div_sum = sum(divisors(a))
        if a != div_sum and a == divisors(div_sum):
            sum_of_amicables += a
    return sum_of_amicables

def divisors(num):
    divisors = [1]
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            divisors.append(i)
            if i != num // i:
                divisors.append(num // i)
    return divisors
