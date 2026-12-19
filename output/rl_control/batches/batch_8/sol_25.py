def dog_age(human_age):
    # The first two human years are equivalent to 12 dog years
    if human_age <= 2:
        return human_age * 12
    # After the first two human years, each additional human year is equivalent to 4 dog years
    else:
        return (human_age - 2) * 4 + 24
