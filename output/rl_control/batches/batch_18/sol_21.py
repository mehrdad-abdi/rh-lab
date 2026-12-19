import math

def area_tetrahedron(a):
    # Calculate the area of the base triangle
    base_triangle_area = 0.5 * a * a * math.sqrt(3)
    # Calculate the height of the tetrahedron
    height = math.sqrt(3) / 3 * a
    # Calculate the area of the four triangular faces
    face_area = 0.5 * a * height
    # Calculate the total area
    total_area = base_triangle_area + 4 * face_area
    return total_area
