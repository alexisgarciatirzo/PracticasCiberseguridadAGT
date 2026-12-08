import rsa

(pub_key, priv_key) = rsa.newkeys(2048)

with open("public_key1.pem", "wb") as f:
    f.write(pub_key.save_pkcs1())

with open("private_key1.pem", "wb") as f:
    f.write(priv_key.save_pkcs1())

print("Llaves generadas correctamente.")