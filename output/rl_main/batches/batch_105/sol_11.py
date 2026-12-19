def remove_Occ(string, char):
    string = string.replace(char, "", 1)  # Remove first occurrence
    string = string.replace(char, "", 1)  # Remove last occurrence
    return string
