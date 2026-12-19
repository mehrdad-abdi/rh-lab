def odd_Equivalent(s, n):
    count = 0
    for _ in range(n):
        s = s[-1] + s[:-1]  # Rotate the string to the left by one character
        if int(s, 2) % 2 != 0:  # Check if the rotated string represents an odd number
            count += 1
    return count

# Test cases
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
