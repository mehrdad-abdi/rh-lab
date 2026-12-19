import math

def catalan_number(n):
    if n <= 1:
        return 1
    else:
        result = 0
        for i in range(n):
            result += catalan_number(i) * catalan_number(n-i-1)
        return result // (n + 1)
