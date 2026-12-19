def remove_Occ(s, c):
    first_occurrence_index = s.find(c)
    last_occurrence_index = s.rfind(c)
    
    if first_occurrence_index == -1 or last_occurrence_index == -1:
        return s  # Character not found in the string
    
    first_part = s[:first_occurrence_index]
    second_part = s[last_occurrence_index + 1:]
    
    return first_part + second_part

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
