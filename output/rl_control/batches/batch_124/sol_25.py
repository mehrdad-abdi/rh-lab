def remove_Occ(s, c):
    index1 = s.find(c)
    index2 = s.rfind(c)
    
    if index1 == -1:
        return s
    elif index1 == index2:
        return s[:index1] + s[index1+1:]
    else:
        return s[:index1] + s[index1+1:index2] + s[index2+1:]

# Check function to verify the correctness of the solution
def check_solution():
    assert remove_Occ("hello","l") == "heo"
    assert remove_Occ("abcda","a") == "bcd"
    assert remove_Occ("PHP","P") == "H"
    assert remove_Occ("banana","a") == "bnn"
    assert remove_Occ("orange","x") == "orange"
    print("All tests passed!")

check_solution()
