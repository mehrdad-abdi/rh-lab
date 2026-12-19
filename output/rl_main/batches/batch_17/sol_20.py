def is_Diff(num):
    digits = [int(d) for d in str(num)]
    sum_odd = sum(digits[::2])
    sum_even = sum(digits[1::2])
    return sum_odd == sum_even * 2
