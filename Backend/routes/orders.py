from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import mysql
import json

orders_bp = Blueprint('orders', __name__)


# CREAR PEDIDO (CHECKOUT)
@orders_bp.route('/', methods=['POST'])
@jwt_required()
def create_order():
    user_id = get_jwt_identity()
    cursor = mysql.connection.cursor()

    try:
        cursor.execute("""
            SELECT c.product_id, c.quantity, p.unit_price, p.iva, p.name
            FROM cart c
            JOIN products p ON c.product_id = p.id
            WHERE c.user_id = %s
        """, (user_id,))
        items = cursor.fetchall()

        if not items:
            return jsonify({'msg': 'Carrito vacío'}), 400

        total = 0
        order_items = []

        for product_id, quantity, unit_price, iva, name in items:
            subtotal = quantity * float(unit_price)
            iva_amount = subtotal * float(iva) / 100
            total += subtotal + iva_amount

            order_items.append({
                'product_id': product_id,
                'name': name,
                'quantity': quantity,
                'unit_price': float(unit_price),
                'iva': float(iva),
                'subtotal': round(subtotal, 2)
            })

        total = round(total, 2)

        cursor.execute("""
            INSERT INTO orders (user_id, total, items)
            VALUES (%s, %s, %s)
        """, (user_id, total, json.dumps(order_items)))

        order_id = cursor.lastrowid

        cursor.execute("DELETE FROM cart WHERE user_id = %s", (user_id,))
        mysql.connection.commit()

        return jsonify({
            'msg': 'Pedido creado correctamente',
            'order_id': order_id,
            'total': total,
            'items': order_items
        }), 201

    except Exception as e:
        mysql.connection.rollback()
        return jsonify({'msg': f'Error creando pedido: {str(e)}'}), 500
    finally:
        cursor.close()


# MIS PEDIDOS
@orders_bp.route('/', methods=['GET'])
@jwt_required()
def get_my_orders():
    user_id = get_jwt_identity()
    cursor = mysql.connection.cursor()

    try:
        cursor.execute("""
            SELECT id, order_date, total, items
            FROM orders
            WHERE user_id = %s
            ORDER BY order_date DESC
        """, (user_id,))

        orders = []
        for row in cursor.fetchall():
            orders.append({
                'id': row[0],
                'order_date': row[1].isoformat() if row[1] else None,
                'total': float(row[2]),
                'items': json.loads(row[3])
            })

        return jsonify(orders), 200
    except Exception as e:
        return jsonify({'msg': f'Error obteniendo pedidos: {str(e)}'}), 500
    finally:
        cursor.close()