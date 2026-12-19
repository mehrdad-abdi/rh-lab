def amicable_numbers_sum(n):
    def is_amicable(a):
        sum_ = 1
        for i in range(2, int(a**0.5) + 1):
            if a % i == 0:
                sum_ += i
                if i != a // i:
                    sum_ += a // i
        return sum_ == a

    amicable_numbers = set()
    for i in range(2, n + 1):
        if is_amicable(i):
            amicable_numbers.add(i)
            amicable_numbers.add(sum(i))

    return sum(amicable_numbers) - n  # Subtract n to exclude the number itself
