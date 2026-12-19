def dog_age(human_years):
    if human_years <= 2:
        return 10.5 * human_years
    else:
        return 21 + (human_years - 2) * 4
