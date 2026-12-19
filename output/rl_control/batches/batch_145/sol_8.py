def dog_age(human_years):
    if human_years < 0:
        return "Invalid age"
    elif human_years <= 2:
        dog_years = human_years * 10.5
    else:
        dog_years = 21 + (human_years - 2) * 4
    return dog_years
