def dog_age(human_years):
    if human_years <= 2:
        dog_years = human_years * 10.5
    else:
        dog_years = 2 * 10.5 + (human_years - 2) * 4
    return dog_years

# Check function to verify the correctness of the solution
def check_solution():
    assert dog_age(12) == 61
    assert dog_age(15) == 73
    assert dog_age(24) == 109
    print("All test cases passed!")

check_solution()
