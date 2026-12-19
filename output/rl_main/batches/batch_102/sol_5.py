def is_Diff(n):
    s = str(n)
    odd_sum = 0
    even_sum = 0
    for i, digit in enumerate(s):
        if i % 2 == 0:
            odd_sum += int(digit)
        else:
            even_sum += int(digit)
    return (odd_sum - even_sum) % 11 == 0
