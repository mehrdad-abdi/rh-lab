def dog_age(human_years):
    if human_years < 0:
        return "Error: Age cannot be negative."
    elif human_years <= 2:
        return human_years * 10.5
    elif human_years <= 5:
        return 21 + (human_years - 2) * 4
    else:
        return 21 + 24 + (human_years - 5) * 5
