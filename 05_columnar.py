# Columnar Transposition Cipher: Encryption and Decryption
# Repeated letters in the key are handled by their original positions.

def get_column_order(key):
    return sorted(range(len(key)), key=lambda i: (key[i], i))


def columnar_encrypt(message, key):
    columns = len(key)
    rows = (len(message) + columns - 1) // columns
    padded = message.ljust(rows * columns, "X")

    grid = []
    for i in range(0, len(padded), columns):
        grid.append(padded[i:i + columns])

    encrypted = ""
    for col in get_column_order(key):
        for row in grid:
            encrypted += row[col]

    return encrypted


def columnar_decrypt(ciphertext, key, original_length):
    columns = len(key)
    rows = len(ciphertext) // columns
    grid = [["" for _ in range(columns)] for _ in range(rows)]

    order = get_column_order(key)
    index = 0

    for col in order:
        for row in range(rows):
            grid[row][col] = ciphertext[index]
            index += 1

    message = ""
    for row in grid:
        message += "".join(row)

    return message[:original_length]


message = input("Enter the message (letters/numbers; spaces are allowed): ").strip()
key = input("Enter the keyword: ").strip().upper()

if not message:
    print("Error: Message cannot be empty.")
elif not key or not key.isalpha():
    print("Error: Keyword must contain only letters.")
else:
    encrypted = columnar_encrypt(message, key)
    decrypted = columnar_decrypt(encrypted, key, len(message))

    print("Original message :", message)
    print("Encrypted message:", encrypted)
    print("Decrypted message:", decrypted)
