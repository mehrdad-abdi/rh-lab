import math

def area_tetrahedron(side_length):
    # Calculate the length of the edges of the tetrahedron
    edge_length = side_length
    
    # Calculate the area of one equilateral triangle
    triangle_area = (math.sqrt(3) / 4) * (edge_length ** 2)
    
    # The total surface area of a tetrahedron with 4 equilateral triangular faces is 4 times the area of one face
    total_surface_area = 4 * triangle_area
    
    return total_surface_area
