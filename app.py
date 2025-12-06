from flask import Flask, request, jsonify
from models import Usuario, Session, crear_tablas

app = Flask(__name__)

crear_tablas()

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    session = Session()

    nuevo = Usuario(
        nombre=data["nombre"],
        empresa=data["empresa"],
        salario=data["salario"],
        antiguedad=data["antiguedad"]
    )

    session.add(nuevo)
    session.commit()

    return jsonify({
        "status": "ok",
        "message": "Usuario guardado en la base de datos",
        "id": nuevo.id,
        "data": data
    })

@app.route("/usuarios", methods=["GET"])
def listar():
    session = Session()
    usuarios = session.query(Usuario).all()

    lista = []
    for u in usuarios:
        lista.append({
            "id": u.id,
            "nombre": u.nombre,
            "empresa": u.empresa,
            "salario": u.salario,
            "antiguedad": u.antiguedad
        })

    return jsonify(lista)

if __name__ == "__main__":
    app.run(debug=True)
