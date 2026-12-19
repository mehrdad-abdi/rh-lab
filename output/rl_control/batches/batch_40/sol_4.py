def remove_Occ(string, character):
    # Find the first occurrence of the character
    first_index = string.find(character)
    if first_index == -1:
        return string  # Character not found, return original string
    # Find the last occurrence of the character
    last_index = string.rfind(character)
    if last_index == -1:
        return string  # Character not found, return original string
    # Replace the first occurrence with an empty string
    string = string[:first_index] + string[first_index + 1:]
    # Replace the last occurrence with an empty string
    string = string[:last_index] + string[last_index + 1:]
    return string
