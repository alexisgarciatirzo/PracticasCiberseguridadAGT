import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

key_chacha = os.urandom(32)
nonce_chacha = os.urandom(16)
data = b"Hoy amanecio nublado"

chiper_chacha = Cipher(algorithms.ChaCha20(key_chacha, nonce_chacha), None)
encriptador_chacha= chiper_chacha.encryptor()
cifrado_chacha = encriptador_chacha.update(data) + encriptador_chacha.finalize()
desencriptador_chacha = chiper_chacha.decryptor()
descifrado_chacha = desencriptador_chacha.update(cifrado_chacha) + desencriptador_chacha.finalize()

print("La llave es: ")
print(key_chacha)
print("Cifrado: ")
print(cifrado_chacha)
print("Descifrado: ")
print(descifrado_chacha)