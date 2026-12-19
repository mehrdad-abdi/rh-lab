def remove_Occ(s, char):
    first_index = s.find(char)
    last_index = s.rfind(char)
    
    # Remove the first occurrence
    if first_index != -1:
        s = s[:first_index] + s[first_index + 1:]
    
    # Remove the last occurrence
    if last_index != -1:
        s = s[:last_index] + s[last_index + 1:]
    
    return s

# Check function to verify the correctness of the solution
def check_solution():
    assert remove_Occ("hello","l") == "heo"
    assert remove_Occ("abcda","a") == "bcd"
    assert remove_Occ("PHP","P") == "H"
    print("All tests passed!")

check_solution()
