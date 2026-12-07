import hashlib
texto = "prueba de hash"
hash_fijo = hashlib.sha1(texto.encode("UTF-8")).hexdigest()
print("Texto original: ", texto)
print("Hash SHA1: ", hash_fijo)

hash_fijo2 = hashlib.sha256(texto.encode("UTF-8")).hexdigest()
print("Hash SHA256: ", hash_fijo2)

with open("spider.png", "rb") as file:
    spider = file.read()
    has_spider = hashlib.sha256(spider).hexdigest()
    file.close()

print("Hash SHA256 spider: ", has_spider)