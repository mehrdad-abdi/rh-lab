import math

def area_tetrahedron(s):
    # Calculate the area of the base triangle
    area_base = math.sqrt(3) / 4 * s ** 2
    # Calculate the area of the four triangular faces
    area_faces = 4 * math.sqrt(3) / 4 * s ** 2
    # Calculate the total area
    total_area = area_base + area_faces
    return total_area
