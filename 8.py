import math

a = int(input())
b = int(input())
c = int(input())
angle_a = math.degrees(math.acos((a ** 2 + c ** 2 - b ** 2) / (2 * a * c)))
angle_b = math.degrees(math.acos((a ** 2 + b ** 2 - c ** 2) / (2 * a * b)))
angle_c = 180 - angle_a - angle_b
print(angle_a, angle_b, angle_c, sep='\n')