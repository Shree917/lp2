from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

key = b'randomky'

cipher = DES.new(key,DES.MODE_ECB)

text = input("Enter Message: ")

text_bytes = text.encode()

padded_text = pad(text_bytes,8)

encrypted_text = cipher.encrypt(padded_text)

print("Encrypted Text: ", encrypted_text)

decrypted_padded = cipher.decrypt(encrypted_text)

decrypted_text = unpad(decrypted_padded,8)

print("Decrypted tex: ",decrypted_text.decode())