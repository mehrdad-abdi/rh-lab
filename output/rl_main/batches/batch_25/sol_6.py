def extract_even(arr):
    result = []
    for item in arr:
        if isinstance(item, tuple):
            result.append(extract_even(item))
        elif isinstance(item, int) and item % 2 == 0:
            result.append(item)
    return tuple(result)
