def is_Diff(n):
    digits = [int(digit) for digit in str(n)]
    sum_of_even = sum(digits[::2])
    sum_of_odd = sum(digits[1::2])
    return (sum_of_even - sum_of_odd) % 11 == 0
