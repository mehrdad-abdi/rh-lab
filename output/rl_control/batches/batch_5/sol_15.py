def sum_of_digits(lst):
    return sum(int(digit) for sublist in lst for digit in sublist if isinstance(digit, int))
