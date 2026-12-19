def dog_age(years):
    # Calculate the age in dog's years
    if years <= 2:
        return years * 10.5
    else:
        return 21 + (years - 2) * 4
