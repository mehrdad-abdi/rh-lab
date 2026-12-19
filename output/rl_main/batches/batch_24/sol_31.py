def amicable_numbers_sum(n):
    amicable_numbers = set()
    for i in range(1, n + 1):
        div_sum = sum([j for j in range(1, i) if i % j == 0])
        if i == div_sum:
            continue
        if i < div_sum:
            amicable_numbers.add(i)
        else:
            amicable_numbers.add(div_sum)
    return sum(amicable_numbers)
