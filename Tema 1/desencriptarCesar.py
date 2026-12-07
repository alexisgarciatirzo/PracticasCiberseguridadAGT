def desencriptar_cesar_ascii(texto_cifrado, llave):
    texto_descifrado = ""
    
    for caracter in texto_cifrado:
        # Obtenemos el código ASCII de cada carácter, le restamos la llave
        # y lo convertimos de nuevo a texto
        codigo_original = ord(caracter) - llave
        texto_descifrado += chr(codigo_original)
        
    return texto_descifrado

def main():
    print("DESENCRIPTADOR CÉSAR (ASCII)")
    
    texto_cifrado = input("Ingrese el texto cifrado: ")
    
    while True:
        try:
            llave = int(input("Ingrese la llave: "))
            break
        except ValueError:
            print("Ingrese un número entero válido.")

    resultado = desencriptar_cesar_ascii(texto_cifrado, llave)
    
    print("\n")
    print("Texto descifrado:")
    print(resultado)

if __name__ == "__main__":
    main()