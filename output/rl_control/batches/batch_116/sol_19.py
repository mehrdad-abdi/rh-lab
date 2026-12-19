def dog_age(human_years):
    # First 2 years of dog life are equivalent to 10.5 human years
    if human_years <= 2:
        dog_years = human_years * 10.5
    # After the first 2 years, each year is equivalent to 4 human years
    else:
        dog_years = 21 + (human_years - 2) * 4
    return dog_years

# Test cases to verify the correctness of the function
assert dog_age(12) == 61
assert dog_age(15) == 73
assert dog_age(24) == 109
