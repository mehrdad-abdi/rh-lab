def is_Diff(n):
    str_n = str(n)
    odd_sum = 0
    even_sum = 0
    for i in range(len(str_n)):
        if i % 2 == 0:
            even_sum += int(str_n[i])
        else:
            odd_sum += int(str_n[i])
    return (even_sum - odd_sum) % 11 == 0
