from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

key = RSA.generate(2048)

public_key = key.publickey()

encryptor = PKCS1_OAEP.new(public_key)

msg = input("Enter the message: ")

msg_bytes = msg.encode()

encrypted_msg = encryptor.encrypt(msg_bytes)

print("Encrypted Message: \n",encrypted_msg)

decryptor = PKCS1_OAEP.new(key)

decrypted_msg = decryptor.decrypt(encrypted_msg)

print("Decrypted msg: \n",decrypted_msg.decode())



