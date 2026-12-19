def is_Diff(n):
    digits = [int(d) for d in str(n)]
    even_sum = sum(digits[::2])
    odd_sum = sum(digits[1::2])
    return abs(even_sum - odd_sum) % 11 == 0
