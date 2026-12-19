def dog_age(years):
    # First 2 years are 10.5 human years per year
    if years <= 2:
        return years * 10.5
    # After the first 2 years, each additional year is 4 human years
    else:
        return 21 + (years - 2) * 4
