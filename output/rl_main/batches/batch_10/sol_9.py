def dog_age(years):
    # A 12-year-old dog is 4 years old in dog years
    if years <= 12:
        return years * 4
    # For years after 12, 1 dog year is equivalent to 7 human years
    else:
        return 4 * 12 + (years - 12) * 7
