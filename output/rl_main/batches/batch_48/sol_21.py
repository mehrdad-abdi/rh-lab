def dog_age(human_years):
    # First year is 15 human years
    if human_years <= 1:
        return 15
    # Each subsequent year is 4 human years more than the previous one
    else:
        # For the first year, we add 15
        # For the rest, we add 4 for each year
        return 15 + 4 * (human_years - 1)
