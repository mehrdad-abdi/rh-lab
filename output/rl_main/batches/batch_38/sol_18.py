def is_Diff(number):
    sum_even = 0
    sum_odd = 0
    for i in range(len(str(number))):
        if i % 2 == 0:
            sum_even += int(str(number)[i])
        else:
            sum_odd += int(str(number)[i])
    return abs(sum_even - sum_odd) % 11 == 0
