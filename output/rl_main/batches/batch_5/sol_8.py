def sum_of_digits(arr):
    def digit_sum(num):
        return sum(int(digit) for digit in str(abs(num)))
    return [digit_sum(num) for num in arr]
