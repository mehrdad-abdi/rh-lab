def is_Diff(n):
    n = str(n)
    odd_sum = sum(int(d) for i, d in enumerate(n) if i % 2 == 0)
    even_sum = sum(int(d) for i, d in enumerate(n) if i % 2 != 0)
    return (odd_sum - even_sum) % 11 == 0
