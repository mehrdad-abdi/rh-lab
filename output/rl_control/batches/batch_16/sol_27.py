def remove_Occ(str, c):
    # Remove the first occurrence of c from the string
    str = str.replace(c, '', 1)
    
    # Remove the last occurrence of c from the string
    str = str.rstrip(c)
    
    return str
