def is_Diff(num):
    digits = list(map(int, str(num)))
    odd_sum = sum(digits[i] for i in range(len(digits)-1, -1, -2))
    even_sum = sum(digits[i] for i in range(0, len(digits), 2))
    return abs(odd_sum - even_sum) % 11 == 0
