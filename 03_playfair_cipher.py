# Playfair Cipher Encryption
# I and J share one cell in the 5x5 matrix.

def create_matrix(key):
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    key = key.upper().replace("J", "I")

    characters = ""

    for char in key + alphabet:
        if char in alphabet and char not in characters:
            characters += char

    matrix = []
    for i in range(0, 25, 5):
        matrix.append(list(characters[i:i + 5]))

    return matrix


def find_position(matrix, char):
    for row in range(5):
        for col in range(5):
            if matrix[row][col] == char:
                return row, col


def prepare_message(message):
    message = message.upper().replace("J", "I")
    message = "".join(char for char in message if char.isalpha())

    if not message:
        return ""

    pairs = []
    i = 0

    while i < len(message):
        first = message[i]

        if i + 1 >= len(message):
            second = "X" if first != "X" else "Q"
            i += 1
        elif message[i] == message[i + 1]:
            second = "X" if first != "X" else "Q"
            i += 1
        else:
            second = message[i + 1]
            i += 2

        pairs.append(first + second)

    return pairs


def playfair_encrypt(message, matrix):
    pairs = prepare_message(message)
    encrypted = ""

    for pair in pairs:
        row1, col1 = find_position(matrix, pair[0])
        row2, col2 = find_position(matrix, pair[1])

        if row1 == row2:
            encrypted += matrix[row1][(col1 + 1) % 5]
            encrypted += matrix[row2][(col2 + 1) % 5]
        elif col1 == col2:
            encrypted += matrix[(row1 + 1) % 5][col1]
            encrypted += matrix[(row2 + 1) % 5][col2]
        else:
            encrypted += matrix[row1][col2]
            encrypted += matrix[row2][col1]

    return encrypted


key = input("Enter the keyword: ").strip()
message = input("Enter the message: ").strip()

if not key or not any(char.isalpha() for char in key):
    print("Error: Keyword must contain at least one letter.")
elif not message or not any(char.isalpha() for char in message):
    print("Error: Message must contain at least one letter.")
else:
    matrix = create_matrix(key)

    print("\nPlayfair 5x5 Matrix:")
    for row in matrix:
        print(" ".join(row))

    print("\nEncrypted message:", playfair_encrypt(message, matrix))
    print("Note: Spaces and punctuation are removed; I and J are treated as I.")
