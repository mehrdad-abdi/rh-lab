def is_Diff(num):
    digits = [int(d) for d in str(num)]
    odd_indexed_sum = sum(digits[i] for i in range(0, len(digits), 2))
    even_indexed_sum = sum(digits[i] for i in range(1, len(digits), 2))
    return abs(odd_indexed_sum - even_indexed_sum) % 11 == 0
