def is_Diff(num):
    s = str(num)
    odd_sum = 0
    even_sum = 0
    for i in range(len(s)):
        if i % 2 == 0:
            even_sum += int(s[i])
        else:
            odd_sum += int(s[i])
    return (odd_sum - even_sum) % 11 == 0
