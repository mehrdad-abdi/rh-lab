def dog_age(human_years):
    # First 2 years of dog's life
    if human_years <= 2:
        dog_years = human_years * 10.5
    else:
        # After 2 years, each human year is equivalent to 4 dog years
        dog_years = 2 * 10.5 + (human_years - 2) * 4
    return dog_years
