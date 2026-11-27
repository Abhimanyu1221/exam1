# Rail Fence Cipher: Encryption and Decryption

def rail_fence_encrypt(message, rails):
    fence = [["" for _ in range(len(message))] for _ in range(rails)]

    row = 0
    direction = 1

    for col, char in enumerate(message):
        fence[row][col] = char

        if row == 0:
            direction = 1
        elif row == rails - 1:
            direction = -1

        row += direction

    encrypted = ""
    for r in range(rails):
        for c in range(len(message)):
            encrypted += fence[r][c]

    return encrypted


def rail_fence_decrypt(ciphertext, rails):
    fence = [["" for _ in range(len(ciphertext))] for _ in range(rails)]

    row = 0
    direction = 1

    # Mark the positions that will contain characters.
    for col in range(len(ciphertext)):
        fence[row][col] = "*"

        if row == 0:
            direction = 1
        elif row == rails - 1:
            direction = -1

        row += direction

    # Fill the marked positions row by row.
    index = 0
    for r in range(rails):
        for c in range(len(ciphertext)):
            if fence[r][c] == "*":
                fence[r][c] = ciphertext[index]
                index += 1

    # Read the fence in zigzag order.
    result = ""
    row = 0
    direction = 1

    for col in range(len(ciphertext)):
        result += fence[row][col]

        if row == 0:
            direction = 1
        elif row == rails - 1:
            direction = -1

        row += direction

    return result


message = input("Enter the message: ").strip()

if not message:
    print("Error: Message cannot be empty.")
else:
    try:
        rails = int(input("Enter number of rails (at least 2): "))

        if rails < 2 or rails > len(message):
            print("Error: Rails must be between 2 and the message length.")
        else:
            encrypted = rail_fence_encrypt(message, rails)
            decrypted = rail_fence_decrypt(encrypted, rails)

            print("Original message :", message)
            print("Encrypted message:", encrypted)
            print("Decrypted message:", decrypted)

    except ValueError:
        print("Error: Number of rails must be an integer.")
