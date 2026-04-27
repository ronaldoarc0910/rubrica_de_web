from flask import Flask, request, jsonify

app = Flask(__name__)

# Base de datos temporal
personajes = []
id_actual = 1

@app.route('/')
def inicio():
    return "API funcionando correctamente"


# CREAR PERSONAJE
@app.route('/personajes', methods=['POST'])
def crear_personaje():
    global id_actual
    
    data = request.json
    
    personaje = {
        "id": id_actual,
        "nombre": data["nombre"],
        "color_piel": data["color_piel"],
        "raza": data["raza"],
        "fuerza": data["fuerza"],
        "agilidad": data["agilidad"],
        "magia": data["magia"],
        "conocimiento": data["conocimiento"]
    }
    
    personajes.append(personaje)
    id_actual += 1
    
    return jsonify(personaje)


# LISTAR PERSONAJES
@app.route('/personajes', methods=['GET'])
def listar_personajes():
    return jsonify(personajes)


# CONSULTAR PERSONAJE POR ID (PEGAR AQUÍ)
@app.route('/personajes/<int:id>', methods=['GET'])
def obtener_personaje(id):
    for p in personajes:
        if p["id"] == id:
            return jsonify(p)
    
    return {"error": "Personaje no encontrado"}, 404

# ACTUALIZAR PERSONAJE
@app.route('/personajes/<int:id>', methods=['PUT'])
def actualizar_personaje(id):
    data = request.json
    
    for p in personajes:
        if p["id"] == id:
            p.update(data)
            return jsonify(p)
    
    return {"error": "Personaje no encontrado"}, 404
# ELIMINAR PERSONAJE
@app.route('/personajes/<int:id>', methods=['DELETE'])
def eliminar_personaje(id):
    for p in personajes:
        if p["id"] == id:
            personajes.remove(p)
            return {"mensaje": "Personaje eliminado"}
    
    return {"error": "Personaje no encontrado"}, 404
# ⚔️ BATALLA ENTRE PERSONAJES
@app.route('/batalla', methods=['POST'])
def batalla():
    data = request.json
    
    id1 = data["id1"]
    id2 = data["id2"]
    
    p1 = next((p for p in personajes if p["id"] == id1), None)
    p2 = next((p for p in personajes if p["id"] == id2), None)
    
    if not p1 or not p2:
        return {"error": "Uno de los personajes no existe"}, 404
    
    puntaje1 = p1["fuerza"]*2 + p1["agilidad"] + p1["magia"]*1.5 + p1["conocimiento"]
    puntaje2 = p2["fuerza"]*2 + p2["agilidad"] + p2["magia"]*1.5 + p2["conocimiento"]
    
    if puntaje1 > puntaje2:
        ganador = p1["nombre"]
    elif puntaje2 > puntaje1:
        ganador = p2["nombre"]
    else:
        ganador = "Empate"
    
    return jsonify({
        "personaje1": p1["nombre"],
        "personaje2": p2["nombre"],
        "puntaje1": puntaje1,
        "puntaje2": puntaje2,
        "ganador": ganador
    })

if __name__ == '__main__':
    app.run(debug=True)