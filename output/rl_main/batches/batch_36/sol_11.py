def tuple_intersection(list1, list2):
    # Create an empty set to store the intersection
    intersection = set()
    
    # Iterate over each tuple in the first list
    for tuple1 in list1:
        # Iterate over each tuple in the second list
        for tuple2 in list2:
            # Check if the current tuples are equal
            if tuple1 == tuple2:
                # Add the tuple to the intersection set
                intersection.add(tuple1)
    
    # Return the intersection set
    return intersection
