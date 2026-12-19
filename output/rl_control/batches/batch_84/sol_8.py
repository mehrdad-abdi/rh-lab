def is_Diff(n):
    return n % 11 == 0

# Check function with provided data points
assert is_Diff(12345) == False
assert is_Diff(1212112) == True
assert is_Diff(1212) == False
