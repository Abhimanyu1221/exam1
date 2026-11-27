# Text Encryption and Decryption using cryptocode
# Install first: pip install cryptocode

import cryptocode


message = input("Enter the text: ")
password = input("Enter encryption key/password: ")

if not message.strip():
    print("Error: Text cannot be empty.")
elif not password:
    print("Error: Encryption key cannot be empty.")
else:
    encrypted = cryptocode.encrypt(message, password)
    decrypted = cryptocode.decrypt(encrypted, password)

    print("\nOriginal text :", message)
    print("Encrypted text:", encrypted)

    if decrypted is not None:
        print("Decrypted text:", decrypted)
    else:
        print("Error: Decryption failed. Check the encryption key.")


# next 



# # Simple Text Encryption and Decryption using XOR

# text = input("Enter the text: ")
# key = input("Enter encryption key: ")

# if not text or not key:
#     print("Error: Text and key cannot be empty.")

# else:
#     # Encryption
#     encrypted = ""

#     for i in range(len(text)):
#         encrypted += chr(ord(text[i]) ^ ord(key[i % len(key)]))

#     # Convert encrypted text into readable hexadecimal
#     encrypted_text = encrypted.encode("utf-8").hex()

#     # Decryption
#     decrypted = ""

#     for i in range(len(encrypted)):
#         decrypted += chr(ord(encrypted[i]) ^ ord(key[i % len(key)]))

#     print("\nOriginal text :", text)
#     print("Encrypted text:", encrypted_text)
#     print("Decrypted text:", decrypted)
