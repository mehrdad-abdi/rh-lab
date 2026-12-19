def dog_age(years):
    # The first two years count as 10.5 human years
    # Each additional year counts as 4 human years
    if years <= 2:
        return years * 10.5
    else:
        return 21 + (years - 2) * 4
