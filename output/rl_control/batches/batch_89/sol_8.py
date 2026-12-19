def remove_Occ(s, c):
    first_index = s.find(c)
    last_index = s.rfind(c)
    if first_index == -1 or last_index == -1:
        return s
    if first_index == last_index:
        return s[:first_index] + s[first_index + 1:]
    else:
        return s[:first_index] + s[first_index + 1:last_index] + s[last_index + 1:]

# Test cases
assert remove_Occ("hello", "l") == "heo"
assert remove_Occ("abcda", "a") == "bcd"
assert remove_Occ("PHP", "P") == "H"
