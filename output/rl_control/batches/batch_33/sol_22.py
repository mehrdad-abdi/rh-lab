def move_num(s):
    # Split the string into parts: alphanumeric and non-alphanumeric characters
    parts = [i for i in s if i.isalnum()] + [i for i in s if not i.isalnum()]
    # Join the alphanumeric part with the non-alphanumeric part
    return ''.join(parts)
