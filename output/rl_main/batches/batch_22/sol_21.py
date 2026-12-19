def dog_age(human_years):
    if human_years < 2:
        return human_years * 10.5
    elif human_years >= 2 and human_years < 13:
        return human_years * 4 + 10.5
    else:
        return human_years * 5 + 21
