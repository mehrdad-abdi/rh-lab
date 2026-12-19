def remove_Occ(s, c):
    pos1 = s.find(c)
    pos2 = s.rfind(c)
    return s[:pos1] + s[pos1+1:pos2] + s[pos2+1:]
