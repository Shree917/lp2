from Crypto.Cipher import AES
from Crypto.Util.Padding import pad,unpad

key = b'randombytekeyaes'

cipher = AES.new(key,AES.MODE_ECB)

text = input("Enter Message: \n")

text_bytes = text.encode()

padded_text = pad(text_bytes,16)

encrypted_text = cipher.encrypt(padded_text)

print("Encrypted Text: \n",encrypted_text)

decrypted_padded = cipher.decrypt(encrypted_text)

decrypted_text = unpad(decrypted_padded,16)

print("Decrypted Text: \n",decrypted_text.decode())
