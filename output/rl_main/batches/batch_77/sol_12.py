def is_Diff(n):
    sum_even = 0
    sum_odd = 0
    length = len(str(n))
    
    for i in range(length):
        if i % 2 == 0:
            sum_even += int(str(n)[i])
        else:
            sum_odd += int(str(n)[i])
    
    return (sum_even - sum_odd) % 11 == 0
