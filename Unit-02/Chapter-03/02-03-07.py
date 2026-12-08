angle_1 = int(input())
angle_2 = int(input())
angle_3 = int(input())
sum = angle_1 + angle_2 + angle_3

if sum == 180 and (0 < angle_1 < 180) and (0 < angle_2 < 180) and (0 < angle_3 < 180):
    print('valid triangle')
    
else:
    print('not a valid triangle')