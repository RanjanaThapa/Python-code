# Hill Cipher Program in Python
# Using a 2x2 key matrix for simplicity

import numpy as np

# Function to convert text to numbers (A=0, B=1, ..., Z=25)
def text_to_numbers(text):
    return [ord(char.upper()) - 65 for char in text if char.isalpha()]

# Function to convert numbers back to text
def numbers_to_text(numbers):
    return ''.join([chr(num % 26 + 65) for num in numbers])

# Function to pad text if odd length (since we use 2x2 matrix)
def pad_text(text):
    if len(text) % 2 != 0:
        text += 'X'  # Add filler letter
    return text

# Encrypt function
def encrypt(text, key_matrix):
    text = pad_text(text)
    numbers = text_to_numbers(text)
    encrypted_numbers = []

    # Process in blocks of 2
    for i in range(0, len(numbers), 2):
        block = np.array(numbers[i:i+2])
        result = np.dot(key_matrix, block) % 26
        encrypted_numbers.extend(result)
    return numbers_to_text(encrypted_numbers)

# Decrypt function
def decrypt(cipher_text, key_matrix):
    numbers = text_to_numbers(cipher_text)
    decrypted_numbers = []

    # Find inverse of key matrix mod 26
    det = int(round(np.linalg.det(key_matrix)))
    det_inv = pow(det % 26, -1, 26)  # Modular inverse of determinant
    adjugate = np.round(det * np.linalg.inv(key_matrix)).astype(int) % 26
    inverse_matrix = (det_inv * adjugate) % 26

    # Process in blocks of 2
    for i in range(0, len(numbers), 2):
        block = np.array(numbers[i:i+2])
        result = np.dot(inverse_matrix, block) % 26
        decrypted_numbers.extend(result)
    return numbers_to_text(decrypted_numbers)

# Main program
if __name__ == "__main__":
    # Example 2x2 key matrix (must be invertible mod 26)
    key_matrix = np.array([[3, 3],
                           [2, 5]])

    text = input("Enter text: ")

    encrypted_text = encrypt(text, key_matrix)
    print("Encrypted text:", encrypted_text)

    decrypted_text = decrypt(encrypted_text, key_matrix)
    print("Decrypted text:", decrypted_text)