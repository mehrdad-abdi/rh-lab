import math

def area_tetrahedron(a):
    # Calculate the area of the base triangle
    base_area = 0.5 * a * a
    
    # Calculate the area of the four lateral faces
    lateral_area = 4 * math.sqrt(3) * a * a
    
    # Sum the areas of the base and lateral faces
    total_area = base_area + lateral_area
    
    return total_area
