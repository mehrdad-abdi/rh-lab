import functools
def sum_of_digits(nums):
    def digit_sum(n):
        return sum(int(digit) for digit in str(abs(n)))
    return functools.reduce(lambda x, y: x + digit_sum(y), nums, 0)
