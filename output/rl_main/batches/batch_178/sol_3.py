from collections import Counter

def tuple_intersection(list1, list2):
    count1 = Counter()
    count2 = Counter()
    
    # Count occurrences of each tuple in the first list
    for tup in list1:
        count1[tup] += 1
    
    # Count occurrences of each tuple in the second list
    for tup in list2:
        count2[tup] += 1
    
    # Find the intersection of the two counts
    intersection_count = count1 & count2
    
    # Convert the count back to tuples
    intersection = [tup for tup, freq in intersection_count.items() for _ in range(freq)]
    
    # Convert the list of tuples back to a set to remove duplicates
    result = set(intersection)
    
    return result
