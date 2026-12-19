import math

def area_tetrahedron(side_length):
    # Calculate the area of one of the equilateral triangles that make up the tetrahedron
    equilateral_triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    
    # Calculate the total surface area of the tetrahedron (4 equilateral triangles)
    total_surface_area = 4 * equilateral_triangle_area
    
    return total_surface_area
