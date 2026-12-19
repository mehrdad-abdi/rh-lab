def remove_Occ(string, char):
    # Remove first occurrence
    while string.startswith(char):
        string = string[1:]
    # Remove last occurrence
    while string.endswith(char):
        string = string[:-1]
    return string
