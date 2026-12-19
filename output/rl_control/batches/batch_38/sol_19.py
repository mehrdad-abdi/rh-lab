def is_Diff(n):
    # Subtract the sum of the odd digits from the sum of the even digits
    sum_odd = sum(int(digit) for digit in str(n) if int(digit) % 2 != 0)
    sum_even = sum(int(digit) for digit in str(n) if int(digit) % 2 == 0)
    return abs(sum_odd - sum_even) % 11 == 0
