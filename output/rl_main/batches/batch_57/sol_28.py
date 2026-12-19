def extract_even(data):
    result = []
    for item in data:
        if isinstance(item, (int, float)):  # Check if the item is an integer or float
            if item % 2 == 0:  # Check if the number is even
                result.append(item)
        elif isinstance(item, tuple):  # Check if the item is a tuple
            result.append(extract_even(item))  # Recursively process nested tuples
    return tuple(result)
