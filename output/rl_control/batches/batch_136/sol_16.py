def dog_age(human_years):
    if human_years <= 2:
        return human_years * 10.5
    else:
        return 21 + (human_years - 2) * 4

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(12, 61), (15, 73), (24, 109)]
    for human_years, expected in test_cases:
        result = dog_age(human_years)
        assert result == expected, f"Expected {expected}, got {result} for human_years={human_years}"
    print("All test cases passed!")

check_solution()
