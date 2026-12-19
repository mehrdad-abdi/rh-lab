def is_Diff(n):
    s = str(n)
    odd_sum = 0
    even_sum = 0
    for i in range(len(s)):
        if i % 2 == 0:
            odd_sum += int(s[i])
        else:
            even_sum += int(s[i])
    return (odd_sum - even_sum) % 11 == 0
