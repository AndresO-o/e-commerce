from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from extensions import mysql

products_bp = Blueprint('products', __name__)


# GET TODOS LOS PRODUCTOS
@products_bp.route('/', methods=['GET'])
def get_products():
    cursor = mysql.connection.cursor()
    try:
        cursor.execute("""
            SELECT p.id, p.name, p.description, p.info, p.unit_price, p.iva,
                   p.category_id, COALESCE(c.name, 'Sin categoría')
            FROM products p
            LEFT JOIN categories c ON p.category_id = c.id
            ORDER BY p.id DESC
        """)

        products = [{
            'id': row[0],
            'name': row[1],
            'description': row[2],
            'info': row[3],
            'unit_price': float(row[4]),
            'iva': float(row[5]),
            'category_id': row[6],
            'category_name': row[7]
        } for row in cursor.fetchall()]

        return jsonify(products), 200
    except Exception as e:
        return jsonify({'msg': f'Error: {str(e)}'}), 500
    finally:
        cursor.close()


# CREAR PRODUCTO
@products_bp.route('/', methods=['POST'])
@jwt_required()
def create_product():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({'msg': 'Debe enviar JSON válido'}), 400

    name = data.get('name')
    description = data.get('description', '')
    info = data.get('info', '')
    unit_price = data.get('unit_price')
    iva = data.get('iva', 0)
    category_id = data.get('category_id')

    if not name or unit_price is None:
        return jsonify({'msg': 'Nombre y precio unitario requeridos'}), 400

    cursor = mysql.connection.cursor()
    try:
        cursor.execute("SELECT id FROM products WHERE name=%s", (name,))
        if cursor.fetchone():
            return jsonify({"msg": "El producto ya existe"}), 409

        if category_id:
            cursor.execute("SELECT id FROM categories WHERE id=%s", (category_id,))
            if not cursor.fetchone():
                return jsonify({"msg": "La categoría no existe"}), 404

        cursor.execute("""
            INSERT INTO products (name, description, info, unit_price, iva, category_id)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (name, description, info, unit_price, iva, category_id))

        mysql.connection.commit()
        return jsonify({
            'msg': 'Producto creado correctamente',
            'id': cursor.lastrowid
        }), 201
    except Exception as e:
        mysql.connection.rollback()
        return jsonify({'msg': f'Error: {str(e)}'}), 500
    finally:
        cursor.close()


# ACTUALIZAR PRODUCTO
@products_bp.route('/<int:product_id>', methods=['PUT'])
@jwt_required()
def update_product(product_id):
    data = request.get_json(silent=True)
    if not data:
        return jsonify({'msg': 'Debe enviar JSON válido'}), 400

    name = data.get('name')
    description = data.get('description', '')
    info = data.get('info', '')
    unit_price = data.get('unit_price')
    iva = data.get('iva', 0)
    category_id = data.get('category_id')

    if not name or unit_price is None:
        return jsonify({'msg': 'Nombre y precio unitario requeridos'}), 400

    cursor = mysql.connection.cursor()
    try:
        cursor.execute("SELECT id FROM products WHERE id=%s", (product_id,))
        if not cursor.fetchone():
            return jsonify({"msg": "Producto no encontrado"}), 404

        if category_id:
            cursor.execute("SELECT id FROM categories WHERE id=%s", (category_id,))
            if not cursor.fetchone():
                return jsonify({"msg": "La categoría no existe"}), 404

        cursor.execute("""
            UPDATE products 
            SET name=%s, description=%s, info=%s, unit_price=%s, iva=%s, category_id=%s
            WHERE id=%s
        """, (name, description, info, unit_price, iva, category_id, product_id))

        mysql.connection.commit()
        return jsonify({'msg': 'Producto actualizado'}), 200
    except Exception as e:
        mysql.connection.rollback()
        return jsonify({'msg': str(e)}), 500
    finally:
        cursor.close()


# ELIMINAR PRODUCTO
@products_bp.route('/<int:product_id>', methods=['DELETE'])
@jwt_required()
def delete_product(product_id):
    cursor = mysql.connection.cursor()
    try:
        cursor.execute("SELECT id FROM products WHERE id=%s", (product_id,))
        if not cursor.fetchone():
            return jsonify({"msg": "Producto no encontrado"}), 404

        cursor.execute("DELETE FROM cart WHERE product_id=%s", (product_id,))
        cursor.execute("DELETE FROM products WHERE id=%s", (product_id,))
        mysql.connection.commit()
        return jsonify({'msg': 'Producto eliminado'}), 200
    except Exception as e:
        mysql.connection.rollback()
        return jsonify({'msg': str(e)}), 500
    finally:
        cursor.close()