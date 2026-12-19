def pack_consecutive_duplicates(lst):
    result = []
    if not lst:  # Check if the list is empty
        return result
    
    current_element = lst[0]
    current_count = 1
    
    for i in range(1, len(lst)):
        if lst[i] == current_element:
            current_count += 1
        else:
            result.append([current_element, current_count])
            current_element = lst[i]
            current_count = 1
    
    result.append([current_element, current_count])  # Append the last group
    
    return result
