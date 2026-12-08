length_list = int(input())
list = []

for i in range(length_list):
    list.insert(0, 1)
    
print(list[:100])
print(f'list length: {len(list)}')
