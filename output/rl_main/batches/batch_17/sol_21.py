def is_Diff(num):
    sum_odd_digits = sum(int(digit) for digit in str(num) if int(digit) % 2 != 0)
    sum_even_digits = sum(int(digit) for digit in str(num) if int(digit) % 2 == 0)
    return sum_odd_digits == sum_even_digits
