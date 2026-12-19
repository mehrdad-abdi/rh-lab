import math

def area_tetrahedron(side_length):
    # Calculate the area of a triangle with side length 'side_length'
    triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Calculate the volume of the tetrahedron using the formula: (side_length ** 3) * sqrt(2) / 12
    volume = (side_length ** 3) * math.sqrt(2) / 12
    # Calculate the area of the tetrahedron using Heron's formula
    a = side_length
    b = side_length
    c = side_length
    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    # The area of the tetrahedron is the sum of the areas of its four triangular faces
    return triangle_area * 4 + area
