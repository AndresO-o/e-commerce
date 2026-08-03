from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from extensions import mysql

categories_bp = Blueprint('categories', __name__)

#  Obtener todas las categorías
@categories_bp.route('/', methods=['GET'])
@jwt_required()
def get_categories():
    cursor = mysql.connection.cursor()
    try:
        cursor.execute("SELECT id, name FROM categories ORDER BY name")
        categories = [{'id': row[0], 'name': row[1]} for row in cursor.fetchall()]
        return jsonify(categories), 200
    except Exception as e:
        return jsonify({'msg': f'Error: {str(e)}'}), 500
    finally:
        cursor.close()


#  Crear nueva categoría
@categories_bp.route('/', methods=['POST'])
@jwt_required()
def create_category():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({'msg': 'Debe enviar JSON válido'}), 400

    name = data.get('name')
    if not name:
        return jsonify({'msg': 'Nombre requerido'}), 400

    cursor = mysql.connection.cursor()
    try:
        cursor.execute("SELECT id FROM categories WHERE name=%s", (name,))
        if cursor.fetchone():
            return jsonify({"msg": "La categoría ya existe"}), 409

        cursor.execute("INSERT INTO categories (name) VALUES (%s)", (name,))
        mysql.connection.commit()
        new_id = cursor.lastrowid

        return jsonify({
            'msg': 'Categoría creada correctamente',
            'id': new_id
        }), 201
    except Exception as e:
        mysql.connection.rollback()
        return jsonify({'msg': f'Error al crear categoría: {str(e)}'}), 500
    finally:
        cursor.close()


#  Actualizar categoría
@categories_bp.route('/<int:category_id>', methods=['PUT'])
@jwt_required()
def update_category(category_id):
    data = request.get_json(silent=True)
    if not data:
        return jsonify({'msg': 'Debe enviar JSON válido'}), 400

    name = data.get('name')
    if not name:
        return jsonify({'msg': 'Nombre requerido'}), 400

    cursor = mysql.connection.cursor()
    try:
        cursor.execute("SELECT id FROM categories WHERE name=%s AND id != %s", (name, category_id))
        if cursor.fetchone():
            return jsonify({"msg": "Ya existe otra categoría con ese nombre"}), 409

        cursor.execute("UPDATE categories SET name=%s WHERE id=%s", (name, category_id))
        mysql.connection.commit()
        return jsonify({'msg': 'Categoría actualizada'}), 200
    except Exception as e:
        mysql.connection.rollback()
        return jsonify({'msg': f'Error al actualizar: {str(e)}'}), 500
    finally:
        cursor.close()


#  Eliminar categoría
@categories_bp.route('/<int:category_id>', methods=['DELETE'])
@jwt_required()
def delete_category(category_id):
    cursor = mysql.connection.cursor()
    try:
        cursor.execute("UPDATE products SET category_id=NULL WHERE category_id=%s", (category_id,))
        cursor.execute("DELETE FROM categories WHERE id=%s", (category_id,))
        mysql.connection.commit()
        return jsonify({'msg': 'Categoría eliminada'}), 200
    except Exception as e:
        mysql.connection.rollback()
        return jsonify({'msg': f'Error al eliminar: {str(e)}'}), 500
    finally:
        cursor.close()


#  Obtener productos por categoría
@categories_bp.route('/<int:category_id>/products', methods=['GET'])
@jwt_required()
def get_products_by_category(category_id):
    cursor = mysql.connection.cursor()
    try:
        cursor.execute("""
            SELECT id, name, description, info, unit_price, iva, category_id 
            FROM products WHERE category_id = %s
        """, (category_id,))

        products = [{
            'id': row[0],
            'name': row[1],
            'description': row[2],
            'info': row[3],
            'unit_price': float(row[4]),
            'iva': float(row[5]),
            'category_id': row[6]
        } for row in cursor.fetchall()]

        return jsonify(products), 200
    except Exception as e:
        return jsonify({'msg': f'Error: {str(e)}'}), 500
    finally:
        cursor.close()