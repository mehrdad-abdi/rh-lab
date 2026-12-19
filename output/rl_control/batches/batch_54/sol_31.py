def dog_age(years):
    if years < 0:
        raise ValueError("Age cannot be negative")
    if years <= 2:
        return years * 10.5
    else:
        return 21 + (years - 2) * 4
