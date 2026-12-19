from collections import Counter

def tuple_intersection(list1, list2):
    # Convert each list of tuples into a Counter object
    counter1 = Counter(sum(list1, ()))
    counter2 = Counter(sum(list2, ()))
    
    # Find the intersection of both Counter objects
    intersection_counter = counter1 & counter2
    
    # Convert the intersection Counter back into a tuple list
    intersection_list = list(intersection_counter.elements())
    
    # Return the list of tuples
    return intersection_list
