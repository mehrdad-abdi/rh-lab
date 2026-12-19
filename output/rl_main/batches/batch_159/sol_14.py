def is_Diff(num):
    digits = [int(digit) for digit in str(num)]
    odd_sum = sum(digits[i] for i in range(0, len(digits), 2))
    even_sum = sum(digits[i] for i in range(1, len(digits), 2))
    return abs(odd_sum - even_sum) % 11 == 0
