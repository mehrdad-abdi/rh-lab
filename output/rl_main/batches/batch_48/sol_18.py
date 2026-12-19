def dog_age(human_age):
    # For the first two years, each human year is equivalent to 10.5 dog years.
    if human_age <= 2:
        return human_age * 10.5
    else:
        # For years after the first two, each human year is equivalent to 4 dog years.
        return 21 + (human_age - 2) * 4
