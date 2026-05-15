CREATE DATABASE IF NOT EXISTS ecommerce;
USE ecommerce;

ALTER USER 'root'@'%' IDENTIFIED WITH mysql_native_password BY 'rootpass';
GRANT ALL PRIVILEGES ON *.* TO 'root'@'%' WITH GRANT OPTION;
FLUSH PRIVILEGES;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(120) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) UNIQUE
);

CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    description TEXT,
    info VARCHAR(255),
    unit_price DECIMAL(10,2),
    iva DECIMAL(5,2),
    category_id INT,
    FOREIGN KEY (category_id) REFERENCES categories(id)
);

CREATE TABLE cart (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    product_id INT,
    quantity INT,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);

CREATE TABLE orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    total DECIMAL(10,2),
    items JSON,
    FOREIGN KEY (user_id) REFERENCES users(id)
);


INSERT INTO users (email, password) VALUES 
('admin@admin.com', '$2b$12$KIXQ4kE2lQ5vU0g8Z7uQ1e3gW5l6z8q3r6H1E6Y7k9n0QwXyZzABC');


INSERT INTO categories (name) VALUES 
('Electrónica'),
('Ropa y Accesorios'),
('Hogar y Cocina'),
('Deportes y Aire Libre'),
('Libros'),
('Juguetes y Juegos'),
('Salud y Belleza'),
('Automotriz');

INSERT INTO products (name, description, info, unit_price, iva, category_id) VALUES

('Smartphone Galaxy S21', 'Teléfono inteligente con pantalla AMOLED de 6.2 pulgadas', '8GB RAM, 128GB almacenamiento, cámara 64MP', 599.99, 21.00, 1),
('Laptop Ultrabook X1', 'Laptop ligera y potente para profesionales', '16GB RAM, 512GB SSD, Intel i7', 1299.99, 21.00, 1),
('Auriculares Bluetooth', 'Audífonos inalámbricos con cancelación de ruido', '30 horas de batería, carga rápida', 89.99, 21.00, 1),

('Camiseta Deportiva', 'Camiseta transpirable para actividades físicas', 'Talla M, color azul, tela dry-fit', 24.99, 21.00, 2),
('Jeans Clásicos', 'Pantalón vaquero de corte recto', 'Talla 32, color azul oscuro, 98% algodón', 49.99, 21.00, 2),
('Mochila Urbana', 'Mochila resistente para uso diario', 'Capacidad 20L, compartimiento para laptop', 39.99, 21.00, 2),

('Licuadora Profesional', 'Licuadora de alta potencia para smoothies', '1200W, 6 velocidades, vaso de vidrio', 79.99, 21.00, 3),
('Juego de Sartenes', 'Set antiadherente de 5 piezas', 'Material cerámico, apto para horno', 89.99, 21.00, 3),
('Robot Aspiradora', 'Aspiradora automática con mapeo inteligente', 'Batería 120 min, control remoto', 249.99, 21.00, 3),

('Bicicleta Montaña', 'Bicicleta de 21 velocidades con suspensión', 'Marco de aluminio, ruedas 27.5 pulgadas', 399.99, 21.00, 4),
('Pelota de Fútbol', 'Balón oficial tamaño #5', 'Superficie suave, cámara de butilo', 29.99, 21.00, 4),
('Cuerda para Saltar', 'Cuerda de velocidad con rodamientos', 'Longitud ajustable, mangos antideslizantes', 12.99, 21.00, 4),


('El Principito', 'Clásico de la literatura infantil', 'Edición ilustrada, tapa dura', 15.99, 10.00, 5),
('Cien Años de Soledad', 'Novela de Gabriel García Márquez', 'Edición conmemorativa', 24.99, 10.00, 5),
('Python para Principiantes', 'Guía práctica de programación', 'Incluye ejercicios y proyectos', 39.99, 10.00, 5),


('Lego Creator', 'Set de construcción de 500 piezas', 'Para mayores de 7 años', 49.99, 21.00, 6),
('Muñeca Artista', 'Muñeca interactiva con accesorios', 'Incluye soporte para dibujar', 34.99, 21.00, 6),
('Juego de Mesa Monopoly', 'Clásico juego de estrategia', 'Para 2-6 jugadores, edición estándar', 29.99, 21.00, 6),


('Cepillo Eléctrico', 'Cepillo de dientes sónico recargable', '3 modos de limpieza, temporizador', 59.99, 21.00, 7),
('Set de Maquillaje', 'Kit completo de 24 piezas', 'Sombras, labiales, brochas', 44.99, 21.00, 7),
('Yoga Mat', 'Tapete antideslizante para yoga', 'Grosor 6mm, incluye correa', 29.99, 21.00, 7),


('Cargador USB Coche', 'Cargador rápido de 36W para automóvil', '2 puertos USB, entrada 12V/24V', 15.99, 21.00, 8),
('Funda para Asiento', 'Protector universal para asientos delanteros', 'A prueba de agua y manchas', 34.99, 21.00, 8),
('Limpiaparabrisas', 'Par de escobillas universales 22"', 'Goma de silicona, instalación fácil', 19.99, 21.00, 8);