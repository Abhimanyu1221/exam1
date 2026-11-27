# Diffie-Hellman Key Exchange Algorithm

def is_prime(number):
    if number < 2:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True


try:
    p = int(input("Enter a prime number p: "))
    g = int(input("Enter generator g: "))

    if not is_prime(p):
        print("Error: p must be a prime number.")
    elif g < 2 or g >= p:
        print("Error: g must be between 2 and p-1.")
    else:
        private_a = int(input("Enter private key of User A (1 to p-2): "))
        private_b = int(input("Enter private key of User B (1 to p-2): "))

        if not (1 <= private_a <= p - 2 and 1 <= private_b <= p - 2):
            print("Error: Private keys must be between 1 and p-2.")
        else:
            # Public keys
            public_a = pow(g, private_a, p)
            public_b = pow(g, private_b, p)

            # Both users calculate the same shared secret.
            shared_a = pow(public_b, private_a, p)
            shared_b = pow(public_a, private_b, p)

            print("\nUser A public key:", public_a)
            print("User B public key:", public_b)
            print("Shared key calculated by A:", shared_a)
            print("Shared key calculated by B:", shared_b)

            if shared_a == shared_b:
                print("Key exchange successful.")
            else:
                print("Key exchange failed.")

except ValueError:
    print("Error: Please enter valid integers.")
