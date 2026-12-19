import re

def sum_of_digits(lst):
    result = 0
    for item in lst:
        if isinstance(item, list):
            result += sum_of_digits(item)
        elif isinstance(item, int):
            result += sum(int(digit) for digit in str(item))
        elif isinstance(item, str):
            result += sum(int(digit) for digit in re.findall('\d', item))
    return result
