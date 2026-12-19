def remove_Occ(s, ch):
    first_occurrence = s.find(ch)
    last_occurrence = s.rfind(ch)
    
    # If both occurrences are found, remove the first one
    if first_occurrence != -1 and last_occurrence != -1 and first_occurrence != last_occurrence:
        return s[:first_occurrence] + s[first_occurrence+1:last_occurrence] + s[last_occurrence+1:]
    else:
        # If only one occurrence is found or both are not found, return the string unchanged
        return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
