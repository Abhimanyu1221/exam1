# Caesar Cipher: Encryption and Decryption

def caesar(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            new_char = chr((ord(char) - start + shift) % 26 + start)
            result += new_char
        else:
            result += char

    return result


message = input("Enter the message: ").strip()

if not message:
    print("Error: Message cannot be empty.")
else:
    try:
        key = int(input("Enter shift key (0 to 25): "))

        if key < 0 or key > 25:
            print("Error: Shift key must be between 0 and 25.")
        else:
            encrypted = caesar(message, key)
            decrypted = caesar(encrypted, -key)

            print("Original message :", message)
            print("Encrypted message:", encrypted)
            print("Decrypted message:", decrypted)

    except ValueError:
        print("Error: Key must be an integer.")
