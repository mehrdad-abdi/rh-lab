def is_Diff(n):
    return (sum(int(digit) for digit in str(n)) - 2 * sum(int(digit) for digit in str(n)[1::2])) % 11 == 0
