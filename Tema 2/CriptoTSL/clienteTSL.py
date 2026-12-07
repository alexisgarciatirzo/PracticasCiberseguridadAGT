import socket
import ssl

HOST = '192.168.3.2'
PUERTO = 5000

# Creamos el contexto sin verificar la Autoridad Certificadora (CA)
contexto = ssl._create_unverified_context()
contexto.check_hostname = False
contexto.verify_mode = ssl.CERT_NONE

try:
    with socket.create_connection((HOST, PUERTO)) as conexion:
        with contexto.wrap_socket(conexion, server_hostname="seguridad.com") as cliente:
            print('Conexión realizada con servidor TLS con éxito')
            mensaje = "conexion segura\n"
            cliente.sendall(mensaje.encode('utf-8'))
            print("Mensaje enviado al servidor TLS")
except Exception as e:
    print(f"Error al conectar con el servidor TLS: {e}")