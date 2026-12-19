def remove_Occ(s, ch):
    first_occurrence_index = s.find(ch)
    last_occurrence_index = s.rfind(ch)
    
    if first_occurrence_index == -1 and last_occurrence_index == -1:
        return s
    
    if first_occurrence_index == -1:
        return s[:last_occurrence_index] + s[last_occurrence_index + 1:]
    elif last_occurrence_index == -1:
        return s[:first_occurrence_index] + s[first_occurrence_index + 1:]
    else:
        return s[:first_occurrence_index] + s[first_occurrence_index + 1:last_occurrence_index] + s[last_occurrence_index + 2:]

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
