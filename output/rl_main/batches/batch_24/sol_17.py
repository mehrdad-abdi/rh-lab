def remove_Occ(string, char):
    string = string.replace(char, '', 1)  # Remove the first occurrence of char
    string = string.replace(char, '', -1)  # Remove the last occurrence of char
    return string
