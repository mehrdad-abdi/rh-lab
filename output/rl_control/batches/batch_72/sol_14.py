def remove_Occ(text, char):
    first_occ = text.find(char)
    last_occ = text.rfind(char)
    
    if first_occ == -1:
        return text
    
    if last_occ == first_occ:
        return text[:first_occ] + text[first_occ + 1:]
    else:
        return text[:first_occ] + text[first_occ + 1:last_occ] + text[last_occ + 1:]
