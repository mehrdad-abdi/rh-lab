def remove_Occ(str1, char):
    if char not in str1:
        return str1
    
    str1 = str1.replace(char, "", 1)
    str1 = str1.replace(char, "", 1)
    
    return str1
