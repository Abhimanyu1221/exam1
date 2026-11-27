
# RSA Password Encryption and Decryption
# No external library required

import math

# Function to check prime number
def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False

    return True


# Function to find modular inverse
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    return None


# Accept username and password
username = input("Enter username: ").strip()
password = input("Enter password: ")

if not username:
    print("Error: Username cannot be empty.")

elif not password:
    print("Error: Password cannot be empty.")

else:
    try:
        # Select two prime numbers
        p = int(input("Enter first prime number: "))
        q = int(input("Enter second prime number: "))

        if not is_prime(p) or not is_prime(q) or p == q:
            print("Error: Enter two different prime numbers.")

        else:
            # Calculate n and phi
            n = p * q
            phi = (p - 1) * (q - 1)

            # Select public key e
            e = 2

            while e < phi:
                if math.gcd(e, phi) == 1:
                    break
                e += 1

            # Calculate private key d
            d = mod_inverse(e, phi)

            if d is None:
                print("Error: Unable to generate private key.")

            else:
                # Encrypt each character
                encrypted = []

                for char in password:
                    encrypted.append(pow(ord(char), e, n))

                # Decrypt each encrypted character
                decrypted = ""

                for value in encrypted:
                    decrypted += chr(pow(value, d, n))

                # Display output
                print("\nUsername:", username)
                print("Password:", password)
                print("Encrypted password:", encrypted)
                print("Decrypted password:", decrypted)

    except ValueError:
        print("Error: Please enter valid integers for prime numbers.")
