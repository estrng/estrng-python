alphabet = [chr(i) for i in range(65, 91)]


def caesar_cipher(text, shift):
    """
    Encrypts the given text using Caesar cipher with the specified shift.

    Args:
        text (str): The text to be encrypted.
        shift (int): The number of positions to shift each letter.

    Returns:
        str: The encrypted text.
    """
    encrypted_text = ""
    for char in text:
        if char.isalpha():
            index = alphabet.index(char.upper())

            new_index = (index + shift) % 26

            if char.isupper():
                encrypted_text += alphabet[new_index]
            else:
                encrypted_text += alphabet[new_index].lower()
        else:
            encrypted_text += char
    return encrypted_text


def caesar_cipher_with_direction(text, shift, direction):
    if direction == "encode":
        return caesar_cipher(text, shift)
    elif direction == "decode":
        return caesar_cipher(text, -shift)
    else:
        raise ValueError("Invalid direction. Use 'encrypt' or 'decrypt'.")


if __name__ == "__main__":
    should_continue = True
    while should_continue:
        direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
        text = input("Type your message:\n").upper()
        shift = int(input("Type the shift number:\n"))

        encrypted_text = caesar_cipher_with_direction(text, shift, direction)
        print(f"The {direction}d text is: {encrypted_text}")

        result = input("Type 'yes' if you want to go again. Otherwise type 'no'.\n")
        if result == "no":
            should_continue = False
            print("Goodbye!")
