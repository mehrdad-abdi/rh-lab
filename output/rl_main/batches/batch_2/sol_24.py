def remove_Occ(string, char):
    # Remove the first occurrence of the character
    string = string.replace(char, "", 1)
    # Remove the last occurrence of the character
    string = string.replace(char, "", 1)
    return string
