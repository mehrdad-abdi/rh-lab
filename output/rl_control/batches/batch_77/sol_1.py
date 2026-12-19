import math

def area_tetrahedron(side_length):
    # Calculate the height of the tetrahedron
    height = (math.sqrt(3) / 3) * side_length ** 2
    
    # Calculate the area of one base triangle
    base_area = (math.sqrt(3) / 4) * side_length ** 2
    
    # Calculate the total surface area
    surface_area = 4 * base_area
    
    # Calculate the total area of the tetrahedron
    total_area = surface_area + height * side_length
    
    return total_area
