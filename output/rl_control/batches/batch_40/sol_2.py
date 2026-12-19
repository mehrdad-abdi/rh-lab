def remove_Occ(string, char):
    if string.count(char) == 0:
        return string
    else:
        string = string.replace(char, '', 1)  # Remove the first occurrence
        string = string.replace(char, '', 1)  # Remove the last occurrence
        return string
