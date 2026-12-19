def is_Diff(n):
    digits = [int(d) for d in str(n)]
    odd_sum = sum(digits[i] for i in range(len(digits)) if i % 2 == 0)
    even_sum = sum(digits[i] for i in range(len(digits)) if i % 2 == 1)
    return (odd_sum - even_sum) % 11 == 0
