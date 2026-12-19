def dog_age(years):
    if years < 0:
        return "Invalid age. Age cannot be negative."
    
    if years <= 2:
        return years * 10.5
    else:
        return 21 + (years - 2) * 4

# Test cases
assert dog_age(12) == 61
assert dog_age(15) == 73
assert dog_age(24) == 109
