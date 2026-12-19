import math

def area_tetrahedron(side_length):
    # Calculate the area of the base triangle (which is an equilateral triangle)
    base_area = (math.sqrt(3) / 4) * (side_length ** 2)
    
    # Calculate the area of one of the triangular faces
    face_area = math.sqrt(3) / 4 * (side_length ** 2)
    
    # Calculate the total area of the four triangular faces
    total_face_area = 4 * face_area
    
    # Calculate the total area of the tetrahedron
    total_area = base_area + total_face_area
    
    return total_area
