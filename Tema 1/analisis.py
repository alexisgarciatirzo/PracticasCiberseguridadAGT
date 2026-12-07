# programa para contar frecuencias de palabras en texto
import matplotlib.pyplot as plt

def leer_archivo(nombre_archivo):
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
    except FileNotFoundError:
        print(f"Error: El archivo '{nombre_archivo}' no existe.")
        return None

    contenido_limpio = contenido.lower()
    
    contenido_limpio = contenido_limpio.replace("\n", " ")
    contenido_limpio = contenido_limpio.replace("\t", " ")
    
    contenido_limpio = contenido_limpio.replace("á", "a")
    contenido_limpio = contenido_limpio.replace("é", "e")
    contenido_limpio = contenido_limpio.replace("í", "i")
    contenido_limpio = contenido_limpio.replace("ó", "o")
    contenido_limpio = contenido_limpio.replace("ú", "u")
    
    signos = [".", ",", ";", ":", "!", "¡", "?", "¿", "(", ")", '"', "'", "&", "-"]
    for signo in signos:
        contenido_limpio = contenido_limpio.replace(signo, "")

    palabras = contenido_limpio.split()
    return palabras

def contar_palabras(palabras):
    if palabras is None:
        return None
    diccionario = {}
    for palabra in palabras:
        if palabra in diccionario:
            diccionario[palabra] += 1
        else:
            diccionario[palabra] = 1
    return diccionario

def graficar_frecuencias(frecuencias):
    if not frecuencias:
        return
    palabras = list(frecuencias.keys())
    valores = list(frecuencias.values())
    
    plt.figure(figsize=(10, 5))
    plt.bar(palabras, valores)
    plt.xlabel("Palabras")
    plt.ylabel("Frecuencia")
    plt.title("Frecuencia de palabras en el archivo")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()

def identifica_moda(frecuencias):
    if not frecuencias:
        return []
    max_frecuencia = max(frecuencias.values())
    moda = [palabra for palabra, frecuencia in frecuencias.items() if frecuencia == max_frecuencia]
    return moda

if __name__ == "__main__":
    nombre_archivo = input("Ingrese el nombre del archivo: ")
    palabras = leer_archivo(nombre_archivo)
    
    if palabras:
        frecuencias = contar_palabras(palabras)
        print("Frecuencia de palabras: ", frecuencias)
        moda = identifica_moda(frecuencias)
        print("La(s) palabra(s) con mayor frecuencia es/son: ", moda)
        graficar_frecuencias(frecuencias)