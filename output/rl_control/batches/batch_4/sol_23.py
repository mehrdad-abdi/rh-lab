import math

def area_tetrahedron(a):
    # Calculate the area of the base triangle
    area_base = 0.5 * a * math.sqrt(3)
    
    # Calculate the area of the four triangular faces
    area_face = math.sqrt(3) * a**2
    
    # Calculate the total area of the tetrahedron
    total_area = area_base + 4 * area_face
    
    return total_area
