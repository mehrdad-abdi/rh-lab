def is_Diff(n):
    # Calculate the difference between the sum of digits at odd places and the sum of digits at even places
    sum_odd = 0
    sum_even = 0
    for i in range(len(str(n))):
        if i % 2 == 0:
            sum_even += int(str(n)[i])
        else:
            sum_odd += int(str(n)[i])
    # Check if the difference is divisible by 11
    return sum_odd - sum_even % 11 == 0
