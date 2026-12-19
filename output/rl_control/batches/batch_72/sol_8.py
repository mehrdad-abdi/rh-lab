def remove_Occ(string, char):
    # Find the first occurrence of the character and replace it with an empty string
    first_occurrence = string.find(char)
    string = string[:first_occurrence] + string[first_occurrence+1:]

    # Find the last occurrence of the character and replace it with an empty string
    last_occurrence = string.rfind(char)
    string = string[:last_occurrence] + string[last_occurrence+1:]

    return string
