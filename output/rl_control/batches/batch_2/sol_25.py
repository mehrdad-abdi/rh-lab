def remove_Occ(text, char):
    return text.replace(char, "", 1).replace(char, "", -1)
