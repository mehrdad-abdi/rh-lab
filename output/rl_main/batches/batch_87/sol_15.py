from collections import Counter

def tuple_intersection(list1, list2):
    # Count occurrences of each tuple in both lists
    count1 = Counter(list1)
    count2 = Counter(list2)
    
    # Find the intersection of both counts
    intersection_count = count1 & count2
    
    # Convert the result back to a set of tuples
    intersection_set = set(intersection_count.elements())
    
    return intersection_set
