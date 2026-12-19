def extract_even(tup):
    result = ()
    for item in tup:
        if isinstance(item, tuple):
            result += (extract_even(item),)
        elif isinstance(item, int):
            if item % 2 == 0:
                result += (item,)
    return result
