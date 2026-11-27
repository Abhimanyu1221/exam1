# Base64 Encoding and Decoding

import base64


message = input("Enter the text: ")

if not message:
    print("Error: Text cannot be empty.")
else:
    # Convert text to bytes and encode it.
    encoded_bytes = base64.b64encode(message.encode("utf-8"))
    encoded_text = encoded_bytes.decode("utf-8")

    # Decode the Base64 text back to the original text.
    try:
        decoded_text = base64.b64decode(encoded_text, validate=True).decode("utf-8")

        print("\nOriginal text :", message)
        print("Base64 encoded:", encoded_text)
        print("Base64 decoded:", decoded_text)

    except (ValueError, UnicodeDecodeError):
        print("Error: Unable to decode the Base64 text.")
