def is_Diff(num):
    return num % 11 == 0

# Check function
def check_is_Diff():
    assert is_Diff(12345) == False
    assert is_Diff(1212112) == True
    assert is_Diff(1212) == False
    print("All tests passed!")

check_is_Diff()
