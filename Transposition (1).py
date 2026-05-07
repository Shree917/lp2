def encrypt(message, key):

    cipher = [''] * key

    for col in range(key):

        pointer = col

        while pointer < len(message):

            cipher[col] += message[pointer]

            pointer += key

    return ''.join(cipher)


def decrypt(cipher_text, key):

    num_cols = key

    num_rows = len(cipher_text) // key

    if len(cipher_text) % key != 0:
        num_rows += 1

    num_shaded = (num_cols * num_rows) - len(cipher_text)

    plain_text = [''] * num_rows

    col = 0
    row = 0

    for c in cipher_text:

        plain_text[row] += c

        row += 1

        if (row == num_rows) or (
            row == num_rows - 1 and col >= num_cols - num_shaded
        ):

            row = 0
            col += 1

    return ''.join(plain_text)


def main():

    message = input("Enter message: ")

    key = int(input("Enter the key: "))

    encrypted_msg = encrypt(message, key)

    print("\nEncrypted Message:", encrypted_msg)

    decrypted_msg = decrypt(encrypted_msg, key)

    print("Decrypted Message:", decrypted_msg)


main()