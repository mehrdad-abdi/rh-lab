def is_Diff(num):
    even_sum = 0
    odd_sum = 0
    i = 0
    while i < len(str(num)):
        if i % 2 == 0:
            even_sum += int(str(num)[i])
        else:
            odd_sum += int(str(num)[i])
        i += 1
    return abs(even_sum - odd_sum) % 11 == 0
