def dog_age(human_age):
    if human_age < 0:
        return "Invalid age. Age must be a non-negative integer."
    elif human_age <= 2:
        return human_age * 10.5
    else:
        return (human_age - 2) * 4 + 21
