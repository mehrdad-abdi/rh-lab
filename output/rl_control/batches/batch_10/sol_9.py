def dog_age(years):
    # First 2 years of dog's life are considered as 10.5 human years
    if years <= 2:
        return years * 10.5
    # After the first 2 years, each year is considered as 4 human years
    else:
        return 21 + (years - 2) * 4
