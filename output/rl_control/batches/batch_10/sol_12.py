def dog_age(human_years):
    if human_years < 1:
        return "Invalid input. Please provide a positive number."
    elif human_years <= 2:
        return human_years * 10.5
    else:
        return 21 + (human_years - 2) * 4
