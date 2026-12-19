def sum_of_digits(arr):
    return sum(sum(int(digit) for digit in str(num)) for num in arr)
