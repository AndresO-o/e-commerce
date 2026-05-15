import os
from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from extensions import mysql

from routes.auth import auth_bp
from routes.categories import categories_bp
from routes.products import products_bp
from routes.carts import cart_bp
from routes.orders import orders_bp

app = Flask(__name__)
CORS(app)

# 🔐 JWT — lee desde variable de entorno, fallback al valor por defecto
app.config["JWT_SECRET_KEY"] = os.environ.get("JWT_SECRET", "super-secret")

# 🐬 MySQL — lee desde variables de entorno del docker-compose
app.config["MYSQL_HOST"]     = os.environ.get("MYSQL_HOST", "db")
app.config["MYSQL_USER"]     = os.environ.get("MYSQL_USER", "appuser")
app.config["MYSQL_PASSWORD"] = os.environ.get("MYSQL_PASSWORD", "apppass")
app.config["MYSQL_DB"]       = os.environ.get("MYSQL_DB", "ecommerce")

mysql.init_app(app)
JWTManager(app)

# Blueprints
app.register_blueprint(auth_bp,       url_prefix="/api/auth")
app.register_blueprint(categories_bp, url_prefix="/api/categories")
app.register_blueprint(products_bp,   url_prefix="/api/products")
app.register_blueprint(cart_bp,       url_prefix="/api/cart")
app.register_blueprint(orders_bp,     url_prefix="/api/orders")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)