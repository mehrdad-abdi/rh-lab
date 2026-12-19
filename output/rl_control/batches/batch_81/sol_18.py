def odd_Equivalent(s, rotations):
    if rotations % 2 == 0:
        return len(s)
    else:
        # Rotate the string and check each rotated string
        for _ in range(rotations):
            s = s[1:] + s[0]
        return len([1 for c in s if int(c) % 2 == 1])

# Test cases
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
