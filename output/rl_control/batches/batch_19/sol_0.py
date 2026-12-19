def extract_even(t):
    even_items = []
    for item in t:
        if isinstance(item, tuple):
            even_items.extend(extract_even(item))
        elif isinstance(item, int) and item % 2 == 0:
            even_items.append(item)
    return tuple(even_items)
