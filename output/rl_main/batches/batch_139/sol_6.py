import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle
    triangle_area = 0.5 * math.sqrt(3) * (side_length ** 2)
    # Calculate the total surface area of a tetrahedron with 4 equilateral triangles
    total_surface_area = 4 * triangle_area
    return total_surface_area
