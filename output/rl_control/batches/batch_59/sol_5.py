import math

def area_tetrahedron(side_length):
    # Calculate the height of the tetrahedron
    height = math.sqrt(3) / 6 * side_length ** 2
    
    # Calculate the area of one base
    base_area = side_length ** 2 * math.sqrt(3) / 4
    
    # Calculate the total surface area of the tetrahedron
    total_surface_area = 4 * base_area
    
    return total_surface_area
