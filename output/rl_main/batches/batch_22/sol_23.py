def dog_age(human_years):
    if human_years < 0:
        return "Age cannot be negative"
    if human_years <= 2:
        return human_years * 10.5
    else:
        return 21 + (human_years - 2) * 4
