def is_Diff(num):
    str_num = str(num)
    odd_sum = 0
    even_sum = 0
    for i in range(len(str_num)):
        if i % 2 == 0:
            even_sum += int(str_num[i])
        else:
            odd_sum += int(str_num[i])
    return (odd_sum - even_sum) % 11 == 0
