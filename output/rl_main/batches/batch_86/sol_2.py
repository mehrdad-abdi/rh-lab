import numpy as np

def sum_of_digits(numbers):
    result = []
    for num in numbers:
        if isinstance(num, list):
            total = sum(sum_of_digits(sublist) for sublist in num)
            result.append(total)
        else:
            total = sum(int(digit) for digit in str(abs(num)))
            result.append(total)
    return np.array(result)
