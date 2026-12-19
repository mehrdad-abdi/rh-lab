def remove_Occ(s, ch):
    start = s.rfind(ch)
    end = s.find(ch)
    if start != -1 and end != -1:
        return s[:start] + s[start+1:end] + s[end+1:]
    return s
