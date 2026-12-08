from flask import Flask, render_template, request
import encriptamientoAsimetrico as ea

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    estado_documento = None
    tipo_estado = None
    nombre_archivo = "sombrero"

    if request.method == "POST":
        accion = request.form.get("accion")
        input_nombre = request.form.get("nombre_archivo", "").strip()

        if input_nombre:
            nombre_archivo = input_nombre

        if accion == "firmar":
            llave_privada = ea.obtener_llave_privada()
            if not llave_privada:
                estado_documento = "Error: No se encontró 'private_key1.pem'."
                tipo_estado = "error"
            else:
                _, estado_documento, tipo_estado = ea.firmar_documento(nombre_archivo, llave_privada)

        elif accion == "verificar":
            llave_publica = ea.obtener_llave_publica()
            if not llave_publica:
                estado_documento = "Error: No se encontró 'public_key1.pem'."
                tipo_estado = "error"
            else:
                _, estado_documento, tipo_estado = ea.verificar_firma(nombre_archivo, llave_publica)

    return render_template(
        "index.html",
        nombre_archivo=nombre_archivo,
        estado_documento=estado_documento,
        tipo_estado=tipo_estado
    )

if __name__ == "__main__":
    app.run(debug=True)