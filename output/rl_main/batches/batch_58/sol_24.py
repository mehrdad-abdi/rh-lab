def sum_of_digits(arr):
    result = []
    for num in arr:
        if isinstance(num, list):
            result.append(sum_of_digits(num))
        else:
            result.append(sum(int(digit) for digit in str(num)))
    return sum(result)
