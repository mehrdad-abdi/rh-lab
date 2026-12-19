def is_Diff(n):
    digits = [int(digit) for digit in str(n)]
    odd_indexed_sum = sum(digits[i] for i in range(0, len(digits), 2))
    even_indexed_sum = sum(digits[i] for i in range(1, len(digits), 2))
    return (odd_indexed_sum - even_indexed_sum) % 11 == 0
