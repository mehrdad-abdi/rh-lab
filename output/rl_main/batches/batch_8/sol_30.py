def dog_age(human_years):
    if human_years < 3:
        dog_years = human_years * 10
    else:
        dog_years = 24 + (human_years - 2) * 4
    return dog_years
