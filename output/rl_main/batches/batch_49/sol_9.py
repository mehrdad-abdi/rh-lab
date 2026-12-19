def is_Diff(number):
    digits = [int(d) for d in str(number)]
    odd_indexed_digits_sum = sum(digits[i] for i in range(0, len(digits), 2))
    even_indexed_digits_sum = sum(digits[i] for i in range(1, len(digits), 2))
    return abs(odd_indexed_digits_sum - even_indexed_digits_sum) % 11 == 0
