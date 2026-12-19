def is_Diff(num):
    return (num - sum(int(digit) for digit in str(num)) % 11 == 0)
