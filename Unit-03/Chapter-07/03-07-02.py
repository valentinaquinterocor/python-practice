M = input()
k_1 = int(input())
k_2 = int(input())
k_3 = int(input())
encrypted = ""
k_count = 0

for char in M:
    if char.isalpha():
        if k_count % 3 == 0:
            current_k = k_1
        elif k_count % 3 == 1:
            current_k = k_2
        else:
            current_k = k_3
            
        if char.isupper():
            base = ord('A')
        else:
            base = ord('a')
    
        new_position = (ord(char) - base + current_k) % 26
        encrypted += chr(base + new_position)
        k_count += 1
    else:
        encrypted += char

print(encrypted)    
