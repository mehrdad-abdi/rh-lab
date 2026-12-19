def is_Diff(n):
    s = str(n)
    odd_sum = sum(int(s[i]) for i in range(0, len(s), 2))
    even_sum = sum(int(s[i]) for i in range(1, len(s), 2))
    return (odd_sum - even_sum) % 11 == 0
