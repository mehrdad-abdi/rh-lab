def tuple_intersection(list1, list2):
    # Create an empty set to store unique intersection elements
    intersection = set()
    # Iterate over each tuple in the first list
    for tuple1 in list1:
        # Iterate over each tuple in the second list
        for tuple2 in list2:
            # Check if the current elements of the tuples are equal
            if tuple1 == tuple2:
                # Add the tuple to the intersection set if it's not already present
                intersection.add(tuple1)
    # Convert the set to a tuple and return it
    return tuple(intersection)
