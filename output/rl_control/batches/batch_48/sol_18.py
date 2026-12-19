def dog_age(yrs):
    if yrs < 0:
        return "Invalid age"
    elif yrs <= 2:
        return yrs * 10.5
    else:
        return 21 + (yrs - 2) * 4
