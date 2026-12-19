def extract_even(mixed_tuple):
    even_list = []
    for item in mixed_tuple:
        if isinstance(item, (int, float)):
            if item % 2 == 0:
                even_list.append(item)
        elif isinstance(item, tuple):
            even_list.extend(extract_even(item))
    return tuple(even_list)
