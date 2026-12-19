def is_Diff(n):
    # Calculate the difference between the sum of digits at even positions and odd positions
    sum_even = sum(int(d) for i, d in enumerate(str(n)) if i % 2 == 0)
    sum_odd = sum(int(d) for i, d in enumerate(str(n)) if i % 2 == 1)
    difference = sum_even - sum_odd
    
    # Check if the difference is divisible by 11
    return difference % 11 == 0

# Test cases
assert is_Diff (12345) == False
assert is_Diff(1212112) == True
assert is_Diff(1212) == False
