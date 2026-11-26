from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import socket

# Generate Bob's RSA key pair
bob_key = RSA.generate(2048)
bob_private = bob_key
bob_public = bob_key.publickey()

# Save Bob's real public key (for Eve to misuse later)
with open("bob_real_public.pem", "wb") as f:
    f.write(bob_public.export_key())

print("Bob's real public key saved as bob_real_public.pem")

# Listen for forwarded messages
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 5001))  # Bob listens on port 5001
server.listen(1)
print("Bob is listening on port 5001...")

conn, addr = server.accept()
ciphertext = conn.recv(4096)

# Decrypt with Bob's private key
cipher = PKCS1_OAEP.new(bob_private)
plaintext = cipher.decrypt(ciphertext)
print("Bob received and decrypted:", plaintext.decode())from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import socket

# Generate Bob's RSA key pair
bob_key = RSA.generate(2048)
bob_private = bob_key
bob_public = bob_key.publickey()

# Save Bob's real public key (for Eve to misuse later)
with open("bob_real_public.pem", "wb") as f:
    f.write(bob_public.export_key())

print("Bob's real public key saved as bob_real_public.pem")

# Listen for forwarded messages
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 5001))  # Bob listens on port 5001
server.listen(1)
print("Bob is listening on port 5001...")

conn, addr = server.accept()
ciphertext = conn.recv(4096)

# Decrypt with Bob's private key
cipher = PKCS1_OAEP.new(bob_private)
plaintext = cipher.decrypt(ciphertext)
print("Bob received and decrypted:", plaintext.decode())