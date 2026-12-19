def remove_Occ(string, char):
    # Remove the first occurrence of char
    first_occurrence = string.find(char)
    if first_occurrence != -1:
        string = string[:first_occurrence] + string[first_occurrence+1:]

    # Remove the last occurrence of char
    last_occurrence = string.rfind(char)
    if last_occurrence != -1:
        string = string[:last_occurrence] + string[last_occurrence+1:]

    return string
