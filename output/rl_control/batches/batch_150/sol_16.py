def dog_age(human_years):
    if human_years < 0:
        return "Invalid age. Age cannot be negative."
    elif human_years <= 2:
        return human_years * 10.5
    else:
        return 21 + (human_years - 2) * 4

# Check function to verify the correctness of the solution
def check():
    assert dog_age(12) == 61, "Test case 1 failed"
    assert dog_age(15) == 73, "Test case 2 failed"
    assert dog_age(24) == 109, "Test case 3 failed"
    print("All test cases passed!")

check()
