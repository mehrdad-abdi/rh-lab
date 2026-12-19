def dog_age(human_age):
    if human_age <= 2:
        dog_years = human_age * 10.5
    else:
        dog_years = 21 + (human_age - 2) * 4
    return dog_years
