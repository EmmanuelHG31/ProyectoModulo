from flask import Flask, request, jsonify
from flask_bcrypt import Bcrypt
import sqlite3

app = Flask(__name__)
bcrypt = Bcrypt(app)

def get_db_connection():
    conn = sqlite3.connect('usuarios.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/registro', methods=['POST'])
def registro():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    # 3b. Validar: mayor a 8 y menor a 10 (es decir, 9 caracteres)
    if not email or not password or not (8 < len(password) < 10):
        return jsonify({"error": "Credenciales Invalidas"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    # 3c. Verificar duplicados
    user_exists = cursor.execute('SELECT * FROM usuarios WHERE email = ?', (email,)).fetchone()
    if user_exists:
        conn.close()
        return jsonify({"error": "El usuario ya existe"}), 409

    # 3d. Crear el hash con bcrypt
    pw_hash = bcrypt.generate_password_hash(password).decode('utf-8')

    # 3e. Guardar y retornar éxito
    try:
        cursor.execute('INSERT INTO usuarios (email, password) VALUES (?, ?)', (email, pw_hash))
        conn.commit()
        conn.close()
        return jsonify({"message": "Usuario Registrado"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)