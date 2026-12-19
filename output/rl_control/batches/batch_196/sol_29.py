def extract_even(mixed_tuple):
    result = ()
    for item in mixed_tuple:
        if isinstance(item, tuple):
            result += (extract_even(item),)
        elif isinstance(item, int):
            if item % 2 == 0:
                result += (item,)
    return result
