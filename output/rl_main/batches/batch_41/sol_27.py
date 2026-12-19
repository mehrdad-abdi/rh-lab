import math

def area_tetrahedron(side):
    a = side
    b = side
    c = side
    d = side
    e = side
    f = side
    
    # Calculate the semi-perimeter
    s = (a + b + c + d + e + f) / 2
    
    # Calculate the area using Heron's formula
    area = math.sqrt(s * (s - a) * (s - b) * (s - c) * (s - d) * (s - e) * (s - f))
    
    return area
