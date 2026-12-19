from collections import Counter

def tuple_intersection(lst1, lst2):
    # Count the occurrences of each tuple in both lists
    count1 = Counter(lst1)
    count2 = Counter(lst2)
    
    # Find the intersection of both counts
    intersection = count1 & count2
    
    # Convert the intersection counts back to tuples
    return set(intersection.elements())
