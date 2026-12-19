def dog_age(human_age):
    dog_years = 0
    if human_age < 1:
        return "Please enter a valid human age"
    elif human_age >= 1 and human_age < 3:
        dog_years = human_age * 10.5
    elif human_age >= 3:
        dog_years = 3 * 10.5 + (human_age - 3) * 4
    return dog_years
