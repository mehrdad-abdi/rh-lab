def remove_Occ(s, char):
    first_occurrence = s.find(char)
    last_occurrence = s.rfind(char)
    if first_occurrence != -1 and last_occurrence != -1:
        if first_occurrence == last_occurrence:
            result = s[:first_occurrence] + s[first_occurrence + 1:]
        else:
            result = s[:first_occurrence] + s[first_occurrence + 1:last_occurrence] + s[last_occurrence + 1:]
    else:
        result = s
    return result

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
