message = input()
amount_to_shift = int(input())
encrypted = ""

for char in message:
    if char != ' ':
        ascii_value = ord(char)
        new_ascii_value = ascii_value + amount_to_shift
        if new_ascii_value < 65:
            new_ascii_value += 26
        elif new_ascii_value > 90:
            new_ascii_value -= 26
       
        new_character = chr(new_ascii_value)
        encrypted += new_character
        
    else:
        encrypted += ' '

print(encrypted)


