def remove_Occ(s, char):
    first_occurrence = s.find(char)
    last_occurrence = s.rfind(char)
    
    if first_occurrence == -1:
        return s
    elif last_occurrence == -1:
        return s
    else:
        # Remove the first occurrence
        s = s[:first_occurrence] + s[first_occurrence + 1:]
        # Remove the last occurrence
        s = s[:last_occurrence] + s[last_occurrence + 1:]
        return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
