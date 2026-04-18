from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)
dataFile = "juegos.json"
# cargas los datos del json
def cargar_datos():
    if not os.path.exists(dataFile):
        return []
    with open(dataFile) as f:
           return json.load(f)
# Guardas los datos del json
def guardar_juego():
    with open(dataFile) as f:
        return json.load(f)
# Examina si esta ese ID
def get_juegoid(juegos):
    if not juegos:
        return 1
    return max([g['id'] for g in juegos]) + 1

#Muestra todos los juegos
@app.route('/api/juegos', methods=['GET'])
def get_all_juegos():
    juegos = guardar_juego()
    return jsonify(juegos)

#Muestra solo un juego con la ID
@app.route("/api/juegos/<int:juego_id>", methods=['GET'])
def get_juego(juego_id):
    juegos = guardar_juego()
    juego = next((j for j in juegos if j['id'] == juego_id), None)
    if not juego:
        return jsonify({'message': 'Juego no encontrado'}), 404
    return jsonify(juego)

#Crea un Juego
@app.route("/api/juegos", methods=['POST'])
def post_juego():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No JSON data provided'}), 400

    required_fields = ['titulo', 'genero', 'anio', 'plataforma', 'rating']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': 'No data provided'}), 400
    if not isinstance(data['titulo'], str) or not data['titulo'].strip():
        return jsonify({'error': 'El título debe ser un string no vacío'}), 400

    if not isinstance(data['rating'], (int, float)) or not (0 <= data['rating'] <= 10):
        return jsonify({'error': 'Rating debe estar entre 0 y 10'}), 400
    juegos = cargar_datos()
    
    nuevo_juego ={
        'id': get_juegoid(juegos),
        'titulo': data['titulo'].strip(),
        'genero': data['genero'].strip(),
        'anio': int(data['anio']),
        'plataforma': data['plataforma'].strip(),
        'rating': float(data['rating'])
    }
    juegos.append(nuevo_juego)
    guardar_juego(juegos)
    return jsonify(juegos), 201

#Actualiza un Juego
@app.route("/api/juegos/<int:juego_id>", methods=['PUT'])
def actualizar_juego(juego_id):
    juegos = cargar_datos()
    juego = next((j for j in juegos if j['id'] == juego_id), None)
    if not juego:
        return jsonify({'message': 'Juego no encontrado'}), 404
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No JSON data provided'}), 400
    if "titulo"  in data:
        if not data['titulo'].strip():
            return jsonify({'message': 'El titulo no puede estar vacio'}), 400
        juego['titulo'] = data['titulo'].strip()
    if "genero" in data:
        juego["genero"] = data['genero'].strip()
    if "anio" in data:
        juego["anio"] = data['anio'].strip()
    if "plataforma" in data:
        juego["plataforma"] = data['plataforma'].strip()
    if 'rating' in data:
        if not (0 <= data['rating'] <= 10):
            return jsonify({'error': 'Rating debe estar entre 0 y 10'}), 400
        juego['rating'] = float(data['rating'])
    guardar_juego()
    return jsonify(juego), 200

#Elimina Juego
@app.route("/api/juegos/<int:juego_id>", methods=['DELETE'])
def eliminar_juego(juego_id):
    juegos = cargar_datos()
    juego= next((j for j in juegos if j['id'] == juego_id), None)
    if not juego:
        return jsonify({'message': f'Juego no encontrado con la id {juego_id}'}), 404
    juegos = [g for g in juegos if g['id'] != juego_id]
    guardar_juego(juegos)
    return jsonify({'message': f'Juego {juego_id} eliminado'}), 200

#error 404
@app.errorhandler(404)
def not_found(error):
    return jsonify({'message': 'Recurso no encontrado'}), 404

#error 400
@app.errorhandler(400)
def bad_request(error):
    return jsonify({'message': 'Bad request'}), 400

#erro 500
@app.errorhandler(500)
def internal_server_error(error):
    return jsonify({'message': 'Internal server error'}), 500



if __name__ == '__main__':

    app.run(debug=True, port=5000)
