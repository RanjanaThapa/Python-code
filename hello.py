# Caesar cipher program in Python

def encrypt(text, shift):
    result = ""
    # Traverse text
    for char in text:
        # Encrypt uppercase characters
        if char.isupper():
            result += chr((ord(char) + shift - 65) % 26 + 65)
        # Encrypt lowercase characters
        elif char.islower():
            result += chr((ord(char) + shift - 97) % 26 + 97)
        # Leave other characters unchanged
        else:
            result += char
    return result

def decrypt(text, shift):
    # Decryption is just encryption with negative shift
    return encrypt(text, -shift)

# Main program
if __name__ == "__main__":
    text = input("Enter text: ")
    shift = int(input("Enter shift number: "))

    encrypted_text = encrypt(text, shift)
    print("Encrypted text:", encrypted_text)

    decrypted_text = decrypt(encrypted_text, shift)
    print("Decrypted text:", decrypted_text)
