import math
radius = 42
angle_degrees = 60
arc_length = (angle_degrees / 360) * 2 * math.pi * radius
side_of_square = arc_length / 4
area_of_square = side_of_square ** 2
print (f"area of square is : {area_of_square : .2f}")