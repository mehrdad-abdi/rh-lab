def is_Diff(number):
    sum_odd = 0
    sum_even = 0
    temp = number
    while temp:
        digit = temp % 10
        if digit % 2 == 0:
            sum_even += digit
        else:
            sum_odd += digit
        temp //= 10
    return abs(sum_odd - sum_even) % 11 == 0
