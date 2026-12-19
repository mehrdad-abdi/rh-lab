def remove_Occ(s, ch):
    index1 = s.rfind(ch)
    index2 = s.find(ch)
    
    if index1 != -1 and index2 != -1:
        if index1 == index2:
            return s[:index1] + s[index1+1:]
        else:
            return s[:index1] + s[index1+1:index2] + s[index2+1:]
    else:
        return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
