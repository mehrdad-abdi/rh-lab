def dog_age(human_years):
    # Early years (up to 2 years) are 10.5 times the human years
    early_years = 2 * 10.5
    # After 2 years, each human year is 4 years old
    after_early_years = (human_years - 2) * 4
    # Total dog age
    dog_age = early_years + after_early_years
    return dog_age
