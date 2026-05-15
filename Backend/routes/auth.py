from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from extensions import mysql
import bcrypt

auth_bp = Blueprint('auth', __name__)

# helper anti errores JSON
def get_json():
    if not request.is_json:
        return None, jsonify({"error": "Debe enviar JSON con Content-Type: application/json"}), 400
    data = request.get_json(silent=True)
    if data is None:
        return None, jsonify({"error": "El cuerpo JSON es inválido o está vacío"}), 400
    return data, None, None


# 📝 REGISTER
@auth_bp.route("/register", methods=["POST"])
def register():
    data, error, code = get_json()
    if error:
        return error, code

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "email y password requeridos"}), 400

    cursor = mysql.connection.cursor()

    # 🔍 verificar si ya existe
    cursor.execute("SELECT id FROM users WHERE email=%s", (email,))
    if cursor.fetchone():
        cursor.close()
        return jsonify({"msg": "El usuario ya existe"}), 409

    # 🔐 encriptar password
    hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

    cursor.execute(
        "INSERT INTO users (email, password) VALUES (%s,%s)",
        (email, hashed.decode("utf-8"))
    )
    mysql.connection.commit()
    cursor.close()

    return jsonify({"msg": "Usuario creado"}), 201


# 🔑 LOGIN
@auth_bp.route("/login", methods=["POST"])
def login():
    data, error, code = get_json()
    if error:
        return error, code

    email = data.get("email")
    password = data.get("password")

    # ✅ Validación que faltaba
    if not email or not password:
        return jsonify({"error": "email y password requeridos"}), 400

    cursor = mysql.connection.cursor()
    cursor.execute("SELECT id, password FROM users WHERE email=%s", (email,))
    user = cursor.fetchone()
    cursor.close()

    if not user:
        return jsonify({"msg": "Usuario no existe"}), 404

    user_id = user[0]
    hashed_password = user[1]

    # 🔍 verificar contraseña
    if not bcrypt.checkpw(password.encode("utf-8"), hashed_password.encode("utf-8")):
        return jsonify({"msg": "Contraseña incorrecta"}), 401

    # 🎟️ crear token JWT
    token = create_access_token(identity=str(user_id))

    return jsonify({
        "msg": "Login correcto",
        "token": token
    }), 200