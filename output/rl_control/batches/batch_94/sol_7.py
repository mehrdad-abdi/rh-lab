def odd_Equivalent(s, n):
    count = 0
    for i in range(n):
        # Rotate the string by 1 position
        s = s[1:] + s[0]
        # Check if the number of 1s in the rotated string is odd
        count += sum(1 for char in s if char == '1')
    return count

# Test cases
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
