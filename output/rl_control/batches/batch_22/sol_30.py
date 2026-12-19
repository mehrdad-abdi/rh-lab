def odd_Equivalent(s, n):
    def rotate(s):
        return s[1:] + s[0]
    
    count = 0
    current = s
    for _ in range(n):
        if int(current, 2) % 2 == 1:
            count += 1
        current = rotate(current)
    return count
