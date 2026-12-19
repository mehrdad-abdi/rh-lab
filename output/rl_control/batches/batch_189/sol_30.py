def remove_Occ(s, ch):
    first_index = s.find(ch)
    last_index = s.rfind(ch)
    if first_index == -1 and last_index == -1:
        return s
    if first_index == last_index:
        return s[:first_index] + s[first_index + 1:]
    else:
        return s[:first_index] + s[first_index + 1:last_index] + s[last_index + 1:]

# Check function with provided data points
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
