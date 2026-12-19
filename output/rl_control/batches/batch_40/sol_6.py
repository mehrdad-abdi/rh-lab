def remove_Occ(string, char):
    first_index = string.find(char)
    last_index = string.rfind(char)
    
    if first_index == -1 and last_index == -1:
        return string
    elif first_index == last_index:
        return string[:first_index]
    else:
        return string[:first_index] + string[first_index+1:last_index] + string[last_index+1:]
