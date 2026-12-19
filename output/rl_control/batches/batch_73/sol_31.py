def extract_even(mixed_tuple):
    even_list = []
    for element in mixed_tuple:
        if isinstance(element, tuple):
            even_sub_tuple = extract_even(element)
            if even_sub_tuple:
                even_list.append(even_sub_tuple)
        elif isinstance(element, int) and element % 2 == 0:
            even_list.append(element)
    return tuple(even_list)
