def pack_consecutive_duplicates(lst):
    # Initialize the result list
    result = []
    # Iterate through the list to find consecutive duplicates
    for i in range(len(lst)):
        # Extract the current element
        current = lst[i]
        # If it's the first element or not consecutive, append a sublist
        if i == 0 or lst[i-1] != current:
            result.append([current])
        # If consecutive, add the current element to the last sublist
        else:
            result[-1].append(current)
    return result
