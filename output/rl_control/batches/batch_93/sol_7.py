def remove_Occ(s, char):
    first_occ = s.find(char)
    last_occ = s.rfind(char)
    
    if first_occ == -1 and last_occ == -1:
        return s  # No occurrences found
    
    if first_occ == last_occ:
        return s[:first_occ] + s[first_occ + 1:]
    else:
        return s[:first_occ] + s[first_occ + 1:last_occ] + s[last_occ + 1:]

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
