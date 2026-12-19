def remove_Occ(string, char):
    string = string.replace(char, '', 1)  # Remove the first occurrence
    string = string.replace(char, '', 1)  # Remove the second occurrence
    return string
