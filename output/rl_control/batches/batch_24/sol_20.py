def remove_Occ(s, c):
    # Find the first occurrence of the character
    first_index = s.find(c)
    # Find the last occurrence of the character
    last_index = s.rfind(c)
    # If the character is not present in the string, return the original string
    if first_index == -1:
        return s
    # If the first and last occurrences are the same, remove the first one
    elif first_index == last_index:
        return s[:first_index] + s[first_index + 1:]
    # Otherwise, remove both occurrences
    else:
        return s[:first_index] + s[first_index + 1:last_index] + s[last_index + 1:]
