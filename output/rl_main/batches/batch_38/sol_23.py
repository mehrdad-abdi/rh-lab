def is_Diff(num):
    sum1 = sum(int(digit) for digit in str(num)[0:-1])
    sum2 = sum(int(digit) for digit in str(num)[-1])
    return sum1 - sum2 == 0
