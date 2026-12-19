def dog_age(human_years):
    # First 2 years of human life are equivalent to 10.5 human years in dog's years
    if human_years <= 2:
        dog_years = human_years * 10.5
    # After 2 years, each additional year is equivalent to 4 human years in dog's years
    else:
        dog_years = 21 + (human_years - 2) * 4
    return dog_years
