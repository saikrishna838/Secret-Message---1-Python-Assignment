def mirror_string(s):
    result = ''
    for char in s:
        if char.isalpha():
            mirrored = chr(ord('a') + (25 - (ord(char.lower()) - ord('a'))))
            result += mirrored
        elif char == ' ':
            result += ' '
    return result
    
input_str = input()
output_str = mirror_string(input_str)
print(output_str)