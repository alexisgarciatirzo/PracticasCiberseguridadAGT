mensaje = input("Ingrese el mensaje a encriptar: ")
llave= input("Ingrese la llave de encriptamiento: ")
texto_encriptado =""
alfabeto="ABCDEFGHIJKLMNÑOPQRSTUVWXYZabcdefghijklmnñopqrstuvwxyz"

for letra in mensaje:
    if letra in alfabeto:
        posicion= alfabeto.index(letra)
        nueva_posicion= (posicion + int(llave)) %len(alfabeto)
        texto_encriptado += alfabeto[nueva_posicion]
        
print("El mensaje encriptado es: "+texto_encriptado)

texto_desencriptado =""
for letra in texto_encriptado:
    if letra in alfabeto:
        posicion2= alfabeto.index(letra)
        nueva_posicion2= (posicion2 - int(llave)) %len(alfabeto)
        texto_desencriptado += alfabeto [nueva_posicion2]
        
print("El mensaje desencriptado es: "+texto_desencriptado)