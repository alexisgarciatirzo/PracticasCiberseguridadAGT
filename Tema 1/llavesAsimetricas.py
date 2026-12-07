from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

def generar_pareja_llaves():
    llave_privada = rsa.generate_private_key(
        public_exponent=65537,
        key_size=1024
    )

    with open("private_key.pem", "wb") as f:
        f.write(
            llave_privada.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.PKCS8,
                encryption_algorithm=serialization.NoEncryption()
            )
        )

    llave_publica = llave_privada.public_key()

    with open("public_key.pem", "wb") as f:
        f.write(
            llave_publica.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            )
        )
    
    print("Pareja de llaves RSA (pública y privada) generada correctamente.")

if __name__ == "__main__":
    generar_pareja_llaves()