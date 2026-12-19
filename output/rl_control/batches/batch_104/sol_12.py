def dog_age(human_years):
    if human_years <= 2:
        dog_years = human_years * 10.5
    else:
        dog_years = 21 + (human_years - 2) * 4
    return dog_years

# Check function to verify the correctness of the solution
def check_dog_age():
    assert dog_age(12) == 61, "Test case 1 failed"
    assert dog_age(15) == 73, "Test case 2 failed"
    assert dog_age(24) == 109, "Test case 3 failed"
    print("All test cases passed!")

check_dog_age()
