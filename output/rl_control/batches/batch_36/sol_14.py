def tuple_intersection(list1, list2):
    # Convert each tuple in the lists to a set to remove duplicates and then find the intersection
    intersection = set(list1) & set(list2)
    return intersection
