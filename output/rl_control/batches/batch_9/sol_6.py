def count_reverse_pairs(arr):
    # Initialize a dictionary to store the count of each reversed string
    reverse_count = {}
    count = 0
    
    # Iterate through each string in the array
    for s in arr:
        # Reverse the string
        reversed_s = s[::-1]
        
        # Check if the reversed string is already in the dictionary
        if reversed_s in reverse_count:
            # Increment the count of reverse pairs
            count += reverse_count[reversed_s]
        
        # Increment the count of the current string in the dictionary
        reverse_count[s] = reverse_count.get(s, 0) + 1
    
    return count
