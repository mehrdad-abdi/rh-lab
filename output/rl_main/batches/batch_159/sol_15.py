def is_Diff(n):
    n = str(n)
    odd_sum = 0
    even_sum = 0
    for i in range(len(n)):
        if i % 2 == 0:
            even_sum += int(n[i])
        else:
            odd_sum += int(n[i])
    return abs(odd_sum - even_sum) % 11 == 0
