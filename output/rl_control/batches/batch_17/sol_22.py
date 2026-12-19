def is_Diff(n):
    str_n = str(n)
    if len(str_n) % 2 != 0:
        return False
    odd_sum = 0
    even_sum = 0
    for i in range(len(str_n)):
        if i % 2 == 0:
            even_sum += int(str_n[i])
        else:
            odd_sum += int(str_n[i])
    return odd_sum - even_sum == 0
