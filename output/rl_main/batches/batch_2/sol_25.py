def remove_Occ(text, char):
    while text.count(char) > 0:
        text = text.replace(char, '', 1)
    return text
