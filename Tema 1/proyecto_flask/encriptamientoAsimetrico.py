import os
import rsa

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def obtener_ruta(nombre_archivo):
    return os.path.join(BASE_DIR, nombre_archivo)

def obtener_llave_publica():
    try:
        with open(obtener_ruta("public_key1.pem"), "rb") as f:
            return rsa.PublicKey.load_pkcs1(f.read())
    except FileNotFoundError:
        print("Error: No se encontró el archivo 'public_key1.pem'.")
        return None

def obtener_llave_privada():
    try:
        with open(obtener_ruta("private_key1.pem"), "rb") as f:
            return rsa.PrivateKey.load_pkcs1(f.read())
    except FileNotFoundError:
        print("Error: No se encontró el archivo 'private_key1.pem'.")
        return None

def firmar_documento(documento_path, llave_privada):
    try:
        ruta_completa_doc = obtener_ruta(documento_path)
        with open(ruta_completa_doc, "rb") as file:
            contenido = file.read()      
        firma = rsa.sign(contenido, llave_privada, 'SHA-256')        
        with open(obtener_ruta("firma_documento.bin"), "wb") as file:
            file.write(firma)
            
        msg = f"Documento '{documento_path}' firmado con éxito."
        print("\n " + msg)
        return True, msg, "info"
    except FileNotFoundError:
        msg = f"Error: No se encontró el archivo '{documento_path}'."
        print("\n " + msg)
        return False, msg, "error"
    except Exception as e:
        msg = f"Error al firmar el documento: {e}"
        print("\n " + msg)
        return False, msg, "error"

def verificar_firma(documento_path, llave_publica):
    try:
        ruta_completa_doc = obtener_ruta(documento_path)
        ruta_completa_firma = obtener_ruta("firma_documento.bin")
        
        with open(ruta_completa_doc, "rb") as f_doc:
            contenido = f_doc.read()            
        with open(ruta_completa_firma, "rb") as f_firma:
            firma = f_firma.read()
            
        rsa.verify(contenido, firma, llave_publica)
        msg = "DOCUMENTO VÁLIDO"
        print("\n La firma es auténtica, el documento no ha sido alterado.")
        return True, msg, "valido"
        
    except FileNotFoundError as e:
        msg = f"Error: Falta un archivo necesario para verificar ({e.filename})."
        print("\n " + msg)
        return False, msg, "error"
    except rsa.VerificationError:
        msg = "DOCUMENTO ALTERADO"
        print("\n La firma NO es auténtica, el documento ha sido modificado.")
        return False, msg, "alterado"
    except Exception as e:
        msg = f"Error al verificar la firma: {e}"
        print("\n " + msg)
        return False, msg, "error"