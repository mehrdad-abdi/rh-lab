def dog_age(human_years):
    if human_years < 0:
        return "Invalid age"
    elif human_years <= 2:
        return human_years * 10.5
    else:
        return 21 + (human_years - 2) * 4

# Check function to verify the correctness of the solution
def check_solution():
    assert dog_age(12) == 61
    assert dog_age(15) == 73
    assert dog_age(24) == 109
    print("All test cases passed!")

check_solution()
