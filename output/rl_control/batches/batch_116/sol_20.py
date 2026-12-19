def dog_age(human_years):
    if human_years <= 0:
        return "Age must be a positive number."
    
    if human_years <= 2:
        return human_years * 10.5
    
    if human_years <= 10:
        return 21 + (human_years - 2) * 4
    
    return 21 + 20 + (human_years - 12) * 5

# Test cases
assert dog_age(12) == 61
assert dog_age(15) == 73
assert dog_age(24) == 109
