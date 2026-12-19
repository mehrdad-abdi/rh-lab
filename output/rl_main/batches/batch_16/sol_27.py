def remove_Occ(str1, char):
    first_index = str1.find(char)
    last_index = str1.rfind(char)
    if first_index != -1 and last_index != -1:
        str1 = str1[:first_index] + str1[first_index+1:last_index] + str1[last_index+1:]
    return str1
