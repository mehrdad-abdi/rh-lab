def dog_age(human_years):
    # First 2 years are 10.5 years each
    if human_years <= 2:
        return human_years * 10.5
    # After 2 years, each year is 4 years
    else:
        return 21 + (human_years - 2) * 4
