def dog_age(human_age):
    if human_age <= 1:
        return human_age * 10.5
    elif human_age <= 2:
        return 10.5 + (human_age - 1) * 4
    else:
        return 10.5 + 8 + (human_age - 2) * 5
