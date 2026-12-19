import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle (subdivided into 6 equilateral triangles)
    triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Calculate the total surface area of the tetrahedron
    total_surface_area = 4 * triangle_area
    return total_surface_area
