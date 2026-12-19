def dog_age(human_years):
    # First year is 10.5 times the human year, second year is 21, and every subsequent year is 4.5 times the previous year
    if human_years <= 2:
        return human_years * 10.5
    else:
        return 2 * 10.5 + (human_years - 2) * 4.5
