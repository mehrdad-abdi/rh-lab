def remove_Occ(s, c):
    # Find the first occurrence of the character and remove it
    first_index = s.find(c)
    if first_index != -1:
        s = s[:first_index] + s[first_index + 1:]
    
    # Find the last occurrence of the character and remove it
    last_index = s.rfind(c)
    if last_index != -1:
        s = s[:last_index] + s[last_index + 1:]
    
    return s

# Check function with provided data points
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
