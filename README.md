E-Commerce

Plataforma de e-commerce fullstack con Flask, MySQL y Vue.js, todo containerizado con Docker.

Requisitos

Docker Desktop instalado y corriendo
Git

Instalación y ejecución

1. Clonar el repositorio
bashgit clone <url-del-repositorio>
cd e-commerce

2. Levantar todos los servicios
bashdocker compose up -d --build

3. Abrir la aplicación
http://localhost:3000

Credenciales por defecto
Email         admin@admin.com 
Contraseña    123456

Comandos útiles
bash# Ver logs de un servicio
docker compose logs backend
docker compose logs db
docker compose logs frontend

# Detener los contenedores
docker compose down

# Detener y eliminar la base de datos (reset completo)
docker compose down -v

# Reconstruir un servicio específico
docker compose up -d --build frontend
docker compose up -d --build backend
