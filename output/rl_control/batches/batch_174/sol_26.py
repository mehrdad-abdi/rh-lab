def remove_Occ(s, char):
    # Remove the first occurrence of the character
    first_occurrence_index = s.find(char)
    if first_occurrence_index != -1:
        s = s[:first_occurrence_index] + s[first_occurrence_index + 1:]
    
    # Remove the last occurrence of the character
    last_occurrence_index = s.rfind(char)
    if last_occurrence_index != -1:
        s = s[:last_occurrence_index] + s[last_occurrence_index + 1:]
    
    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
