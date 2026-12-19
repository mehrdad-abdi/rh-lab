def remove_Occ(s, char):
    first_occurrence = s.find(char)
    if first_occurrence == -1:
        return s
    else:
        s = s[:first_occurrence] + s[first_occurrence + 1:]
        second_occurrence = s.find(char)
        if second_occurrence != -1:
            s = s[:second_occurrence] + s[second_occurrence + 1:]
        return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
