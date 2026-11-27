# Message Digest using hashlib: MD5 and SHA-256

import hashlib


message = input("Enter the message: ")

if not message:
    print("Error: Message cannot be empty.")
else:
    message_bytes = message.encode("utf-8")

    md5_digest = hashlib.md5(message_bytes).hexdigest()
    sha_digest = hashlib.sha256(message_bytes).hexdigest()

    print("\nOriginal message:", message)
    print("MD5 digest      :", md5_digest)
    print("SHA-256 digest  :", sha_digest)
