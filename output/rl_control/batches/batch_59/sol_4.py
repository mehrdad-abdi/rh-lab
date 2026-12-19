import math

def area_tetrahedron(a):
    # Calculate the area of a triangular face
    area_triangle = 0.5 * a * a * math.sqrt(3)
    # Calculate the total area of the tetrahedron
    total_area = 4 * area_triangle
    return total_area
