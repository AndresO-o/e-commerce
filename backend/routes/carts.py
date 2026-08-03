from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import mysql

cart_bp = Blueprint('carts', __name__)

@cart_bp.route('/', methods=['GET'])
@jwt_required()
def get_cart():
    user_id = get_jwt_identity()
    cursor = mysql.connection.cursor()
    try:
        cursor.execute("""
            SELECT c.id, c.product_id, c.quantity, p.name, p.unit_price, p.iva, p.info
            FROM cart c
            JOIN products p ON c.product_id = p.id
            WHERE c.user_id = %s
        """, (user_id,))
        items = [{
            'id': row[0],
            'product_id': row[1],
            'quantity': row[2],
            'product_name': row[3],
            'unit_price': float(row[4]),
            'iva': float(row[5]),
            'info': row[6]
        } for row in cursor.fetchall()]
        return jsonify(items), 200
    except Exception as e:
        return jsonify({'msg': f'Error obteniendo carrito: {str(e)}'}), 500
    finally:
        cursor.close()

@cart_bp.route('/', methods=['POST'])
@jwt_required()
def add_to_cart():
    user_id = get_jwt_identity()
    data = request.get_json(silent=True)

    if not data:
        return jsonify({'msg': 'Debe enviar JSON válido'}), 400

    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)

    if not product_id:
        return jsonify({'msg': 'Producto requerido'}), 400

    if not isinstance(quantity, int) or quantity < 1:
        return jsonify({'msg': 'La cantidad debe ser un entero mayor a 0'}), 400

    cursor = mysql.connection.cursor()
    try:
        # Verificar que el producto existe
        cursor.execute("SELECT id FROM products WHERE id = %s", (product_id,))
        if not cursor.fetchone():
            return jsonify({'msg': 'Producto no encontrado'}), 404

        # Verificar si ya está en el carrito
        cursor.execute("SELECT id, quantity FROM cart WHERE user_id = %s AND product_id = %s",
                       (user_id, product_id))
        existing = cursor.fetchone()

        if existing:
            new_quantity = existing[1] + quantity
            cursor.execute("UPDATE cart SET quantity = %s WHERE id = %s", (new_quantity, existing[0]))
        else:
            cursor.execute("INSERT INTO cart (user_id, product_id, quantity) VALUES (%s, %s, %s)",
                           (user_id, product_id, quantity))

        mysql.connection.commit()
        return jsonify({'msg': 'Producto agregado al carrito'}), 201
    except Exception as e:
        mysql.connection.rollback()
        return jsonify({'msg': f'Error agregando al carrito: {str(e)}'}), 500
    finally:
        cursor.close()

@cart_bp.route('/<int:cart_id>', methods=['PUT'])
@jwt_required()
def update_cart_item(cart_id):
    user_id = get_jwt_identity()
    data = request.get_json(silent=True)

    if not data:
        return jsonify({'msg': 'Debe enviar JSON válido'}), 400

    quantity = data.get('quantity')

    if quantity is None or not isinstance(quantity, int) or quantity < 1:
        return jsonify({'msg': 'Cantidad debe ser un entero mayor a 0'}), 400

    cursor = mysql.connection.cursor()
    try:
        cursor.execute("SELECT id FROM cart WHERE id = %s AND user_id = %s", (cart_id, user_id))
        if not cursor.fetchone():
            return jsonify({'msg': 'Item no encontrado en tu carrito'}), 404

        cursor.execute("UPDATE cart SET quantity = %s WHERE id = %s AND user_id = %s",
                       (quantity, cart_id, user_id))
        mysql.connection.commit()
        return jsonify({'msg': 'Cantidad actualizada'}), 200
    except Exception as e:
        mysql.connection.rollback()
        return jsonify({'msg': f'Error actualizando carrito: {str(e)}'}), 500
    finally:
        cursor.close()

@cart_bp.route('/<int:cart_id>', methods=['DELETE'])
@jwt_required()
def delete_cart_item(cart_id):
    user_id = get_jwt_identity()
    cursor = mysql.connection.cursor()
    try:
        cursor.execute("SELECT id FROM cart WHERE id = %s AND user_id = %s", (cart_id, user_id))
        if not cursor.fetchone():
            return jsonify({'msg': 'Item no encontrado en tu carrito'}), 404

        cursor.execute("DELETE FROM cart WHERE id = %s AND user_id = %s", (cart_id, user_id))
        mysql.connection.commit()
        return jsonify({'msg': 'Producto eliminado del carrito'}), 200
    except Exception as e:
        mysql.connection.rollback()
        return jsonify({'msg': f'Error eliminando del carrito: {str(e)}'}), 500
    finally:
        cursor.close()