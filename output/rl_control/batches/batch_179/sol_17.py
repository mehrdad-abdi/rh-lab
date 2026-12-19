def odd_Equivalent(s, k):
    count = 0
    for i in range(k):
        # Rotate the string by one position to the left
        s = s[1:] + s[0]
        # Check if the count of '1's is odd
        count += s.count('1') % 2
    return count

# Test cases
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
