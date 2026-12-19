import math

def area_tetrahedron(side_length):
    # Calculate the area of the base triangle
    area_base = 0.25 * math.sqrt(3) * (side_length ** 2)
    
    # Calculate the area of the three lateral faces
    area_lateral = 2 * side_length * math.sqrt(3) * (side_length / 2)
    
    # Calculate the total area of the tetrahedron
    total_area = area_base + 3 * area_lateral
    
    return total_area
