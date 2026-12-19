def remove_Occ(s, ch):
    if ch not in s: return s
    start = s.index(ch)
    end = s.rindex(ch)
    return s[:start] + s[end+1:]
