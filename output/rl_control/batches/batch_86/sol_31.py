def dog_age(human_years):
    if human_years < 0:
        return "Error: Age must be non-negative."
    elif human_years <= 2:
        return human_years * 10.5
    else:
        return (2 * 10.5) + ((human_years - 2) * 4)
