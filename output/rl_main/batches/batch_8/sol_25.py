def dog_age(human_age):
    # The first two human years are equivalent to 12 dog years each.
    if human_age <= 2:
        return human_age * 12
    else:
        # After the first two years, each human year is equivalent to 5 dog years.
        return 24 + (human_age - 2) * 5
