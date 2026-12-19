def is_Diff(num):
    sum1 = sum(int(digit) for digit in str(num)[:len(str(num))//2])
    sum2 = sum(int(digit) for digit in str(num)[len(str(num))//2:])
    return abs(sum1 - sum2) % 11 == 0
