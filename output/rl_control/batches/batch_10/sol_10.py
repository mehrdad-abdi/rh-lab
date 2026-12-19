def dog_age(years):
    if years < 0:
        return "Age must be a positive integer"
    elif years <= 2:
        return years * 10.5
    elif years <= 6:
        return (years - 2) * 4 + 21
    else:
        return (years - 6) * 5 + 132
