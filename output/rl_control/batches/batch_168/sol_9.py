def remove_Occ(s, c):
    # Remove the first occurrence
    first_index = s.find(c)
    if first_index != -1:
        s = s[:first_index] + s[first_index + 1:]
    
    # Remove the last occurrence
    last_index = s.rfind(c)
    if last_index != -1:
        s = s[:last_index] + s[last_index + 1:]
    
    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
