import hashlib

text = "Hello World"

# Convert to bytes
text_bytes = text.encode('utf-8')

# Create SHA-256 hash
hash_object = hashlib.sha256(text_bytes)

# Get hexadecimal representation
hash_hex = hash_object.hexdigest()

print("SHA-256 Hash:", hash_hex)