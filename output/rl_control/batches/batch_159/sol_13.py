def is_Diff(number):
    return number % 11 == 0

# Test cases
assert is_Diff (12345) == False
assert is_Diff(1212112) == True
assert is_Diff(1212) == False
