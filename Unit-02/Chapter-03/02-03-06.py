num_1 = float(input())
num_2 = float(input())
num_3 = float(input())

if num_1 > num_2:
    greater_num = num_1
    lesser_num = num_2
else:
    greater_num = num_2
    lesser_num = num_1
    
if lesser_num <= num_3 <= greater_num:
    print('between')
else:
    print('not between')