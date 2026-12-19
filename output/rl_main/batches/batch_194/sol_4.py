def is_Diff(num):
    num_str = str(num)
    odd_sum = 0
    even_sum = 0
    for i in range(len(num_str)):
        if i % 2 == 0:
            even_sum += int(num_str[i])
        else:
            odd_sum += int(num_str[i])
    return (odd_sum - even_sum) % 11 == 0
