def is_Diff(n):
    sum1 = sum(int(digit) for digit in str(n)[:len(str(n))//2])
    sum2 = sum(int(digit) for digit in str(n)[len(str(n))//2:])
    return (sum1 - sum2) % 11 == 0
