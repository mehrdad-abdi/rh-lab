def remove_Occ(s, char):
    if char not in s:
        return s
    first_index = s.find(char)
    last_index = s.rfind(char)
    if first_index == last_index:
        return s[:first_index] + s[first_index + 1:]
    else:
        return s[:first_index] + s[first_index + 1:last_index] + s[last_index + 1:]
