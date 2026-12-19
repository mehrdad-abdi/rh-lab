def remove_Occ(s, char):
    count = 0
    left = []
    right = []
    for i, c in enumerate(s):
        if c == char:
            count += 1
        if count == 1:
            left.append(c)
        elif count == 2:
            right.append(c)
        else:
            right.append(c)
    return ''.join(left) + ''.join(right)

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
