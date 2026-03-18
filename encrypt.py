message = input("Enter your message: ").lower()
shift = int(input("Enter shift value: "))
choice = input("Type 'e' for encryption or 'd' for decryption: ")

result = ""

for char in message:
    if char.isalpha():
        if choice == 'e':
            new_char = chr((ord(char) + shift - 97) % 26 + 97)
        elif choice == 'd':
            new_char = chr((ord(char) - shift - 97) % 26 + 97)
        result += new_char
    else:
        result += char

print("Result:", result)