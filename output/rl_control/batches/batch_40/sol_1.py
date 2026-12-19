def remove_Occ(s, c):
    count = 0
    pos1 = -1
    pos2 = -1
    result = ""
    
    # Find the first occurrence
    for i in range(len(s)):
        if s[i] == c:
            count += 1
            if count == 1:
                pos1 = i
            if count == 2:
                pos2 = i
                break
    
    # Find the second occurrence
    for i in range(len(s) - 1, -1, -1):
        if s[i] == c:
            count -= 1
            if count == 0:
                pos2 = i
                break
    
    # Remove the occurrences
    if pos1 != -1 and pos2 != -1:
        result = s[:pos1] + s[pos1 + 1:pos2] + s[pos2 + 1:]
    else:
        result = s
    
    return result
