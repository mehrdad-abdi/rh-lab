from math import factorial

def bell_number(n):
    if n <= 1:
        return 1
    else:
        result = 0
        for k in range(n + 1):
            result += factorial(n) // (factorial(k) * factorial(n - k))
        return result
