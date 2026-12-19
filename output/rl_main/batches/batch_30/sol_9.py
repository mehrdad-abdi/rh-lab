def dog_age(human_years):
    # First year is 10.5 times the human year, second year is 21, and every subsequent year is 4.5 times the previous year
    return (human_years - 2) * 4.5 + 21 + 10.5
