def is_Diff(n):
    even_sum = 0
    odd_sum = 0
    for i in range(len(str(n))):
        if i % 2 == 0:
            even_sum += int(str(n)[i])
        else:
            odd_sum += int(str(n)[i])
    return abs(even_sum - odd_sum) % 11 == 0
