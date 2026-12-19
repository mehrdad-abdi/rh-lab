def dog_age(dog_years):
    if dog_years <= 2:
        return dog_years * 10.5
    else:
        return 21 + (dog_years - 2) * 4

# Test cases
assert dog_age(12) == 61
assert dog_age(15) == 73
assert dog_age(24) == 109
