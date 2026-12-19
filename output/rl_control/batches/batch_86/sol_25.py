def dog_age(human_years):
    # First 2 years of human life are equivalent to 10.5 dog years
    if human_years <= 2:
        return human_years * 10.5
    # After the first 2 years, each year is equivalent to 4 dog years
    else:
        return 21 + (human_years - 2) * 4
