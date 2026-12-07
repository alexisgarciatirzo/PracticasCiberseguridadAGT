def encriptar(mensaje, llave):
    texto_encriptado = ""
    for letra in mensaje:
        codigo_letra = ord(letra)
        nuevo_codigo = codigo_letra + int(llave)
        texto_encriptado += chr(nuevo_codigo)
    return texto_encriptado

def desencriptar(texto_encriptado, llave):
    texto_desencriptado = ""
    for letra in texto_encriptado:
        codigo_letra = ord(letra)
        nuevo_codigo = codigo_letra - int(llave)
        texto_desencriptado += chr(nuevo_codigo)
    return texto_desencriptado

mensaje = input("Ingrese el mensaje a encriptar: ")
llave = input("Ingrese la llave de encriptamiento: ")
texto_encriptado=""
texto_encriptado= encriptar(mensaje, llave)
print(f"Mensaje encriptado: {texto_encriptado}")
print(f"Mensaje desencriptado: ", desencriptar(texto_encriptado, llave))