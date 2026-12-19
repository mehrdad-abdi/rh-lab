def remove_Occ(string, char):
    first_index = string.find(char)
    last_index = string.rfind(char)
    
    if first_index == -1 or last_index == -1:
        return string
    elif first_index == last_index:
        return string[:first_index]
    else:
        return string[:first_index] + string[first_index+1:last_index] + string[last_index+1:]

# Check function to verify the correctness of the solution
def check_solution():
    assert remove_Occ("hello","l") == "heo"
    assert remove_Occ("abcda","a") == "bcd"
    assert remove_Occ("PHP","P") == "H"
    print("All tests passed!")

check_solution()
