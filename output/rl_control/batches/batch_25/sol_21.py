import math

def area_tetrahedron(a):
    # Calculate the area of the base triangle
    base_area = 0.5 * a * a
    
    # Calculate the area of the four triangular faces
    face_area = math.sqrt(3) / 4 * a * a
    
    # Sum the areas of the base and the four faces
    total_area = base_area + 4 * face_area
    
    return total_area
