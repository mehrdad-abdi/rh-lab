def sum_of_digits(lst):
    return sum(int(digit) for num in lst for digit in str(num))
