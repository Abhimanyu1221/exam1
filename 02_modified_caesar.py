# Modified Caesar Cipher
# The shift changes according to the character position:
# position 0 uses key, position 1 uses key + 1, and so on.

def modified_caesar(text, key, decrypt=False):
    result = ""

    for position, char in enumerate(text):
        if char.isalpha():
            shift = key + position

            if decrypt:
                shift = -shift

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
        key = int(input("Enter numeric key (0 or greater): "))

        if key < 0:
            print("Error: Key cannot be negative.")
        else:
            encrypted = modified_caesar(message, key)
            decrypted = modified_caesar(encrypted, key, decrypt=True)

            print("Original message :", message)
            print("Encrypted message:", encrypted)
            print("Decrypted message:", decrypted)

    except ValueError:
        print("Error: Key must be an integer.")
