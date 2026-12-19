def remove_Occ(string, char):
    string = string.replace(char, "", 1)  # Remove the first occurrence
    return string.replace(char, "", 1)  # Remove the last occurrence
