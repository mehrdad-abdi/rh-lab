import math

def is_octagonal(n):
    i = 1
    while True:
        octagonal_number = i * (3 * i - 2)
        if octagonal_number == n:
            return True
        if octagonal_number > n:
            return False
        i += 1
