# Dissonance | E-Shop

Tienda en línea de ropa desarrollada con Flask como proyecto académico. Incluye gestión de usuarios, categorías, productos y pedidos, con un panel de administración.

![Página principal de Dissonance](captura.png)

## Funcionalidades

**Tienda**
- Catálogo con búsqueda, filtro por categoría y paginación
- Detalle de producto con selector de tallas y productos relacionados
- Carrito de compras y registro de pedidos con control de stock
- Registro, inicio de sesión e historial de pedidos
- Formulario de contacto

**Panel de administración**
- Resumen de ventas, pedidos y productos con poco stock
- Gestión de categorías, productos (con imágenes), clientes y pedidos
- Bandeja de mensajes de contacto

## Tecnologías

- **Backend:** Python 3 y Flask
- **Base de datos:** MySQL / MariaDB, con Flask-SQLAlchemy y Flask-Migrate
- **Autenticación:** Flask-Login
- **Formularios y validación de archivos:** Flask-WTF
- **Interfaz:** Bootstrap 5 y CSS propio

## Equipo y contribuciones

| Integrante | Aporte principal |
| --- | --- |
| Diana Alvarado | Estructura base, modelos y migraciones, autenticación, tienda y carrito, gestión de productos, métricas del panel y mensajes de contacto |
| Amelia Bozano | Gestión de clientes y pedidos, accesos directos del panel, identidad visual de la tienda, catálogo con sincronización automática y configuración para el despliegue |
| Estefania Simbaña | Gestión de categorías, limpieza automática de categorías de prueba, configuración del repositorio y documentación de instalación |

Repositorio original del equipo: [dapdigital/e-shop](https://github.com/dapdigital/e-shop)

## Requisitos previos

- Python 3.10 o superior
- pip
- Git
- MySQL o MariaDB en ejecución local

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/amethv/e-shop.git
cd e-shop
```

### 2. Crear y activar el entorno virtual

```bash
python -m venv .venv
```

Actívalo según tu terminal:

| Terminal | Comando |
| --- | --- |
| Windows (PowerShell) | `.venv\Scripts\Activate.ps1` |
| Windows (Git Bash) | `source .venv/Scripts/activate` |
| Linux / Mac | `source .venv/bin/activate` |

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Crear la base de datos

En MySQL o MariaDB, ejecuta lo siguiente con una contraseña propia:

```sql
CREATE DATABASE ecommerce_db;
CREATE USER 'ecommerce_user'@'localhost' IDENTIFIED BY 'tu-contraseña';
GRANT ALL PRIVILEGES ON ecommerce_db.* TO 'ecommerce_user'@'localhost';
FLUSH PRIVILEGES;
```

### 5. Configurar las variables de entorno

Crea un archivo `.env` en la raíz del proyecto, con la misma contraseña del paso anterior:

```env
FLASK_ENV=development
SECRET_KEY=tu-clave-secreta
DB_USER=ecommerce_user
DB_PASSWORD=tu-contraseña
DB_HOST=localhost
DB_NAME=ecommerce_db
SEED_ADMIN_PASSWORD=contraseña-del-administrador
SEED_CLIENTE_PASSWORD=contraseña-del-cliente
```

No subas el archivo `.env` al repositorio.

### 6. Aplicar las migraciones

Define la variable `FLASK_APP` según tu terminal:

| Terminal | Comando |
| --- | --- |
| Windows (PowerShell) | `$env:FLASK_APP = "run.py"` |
| Windows (CMD) | `set FLASK_APP=run.py` |
| Git Bash / Linux / Mac | `export FLASK_APP=run.py` |

Luego ejecuta:

```bash
flask db upgrade
```

### 7. Cargar los usuarios de prueba

```bash
python seed.py
```

El comando usa las contraseñas que definiste en el `.env`. Si las cambias, vuelve a ejecutarlo para actualizarlas.

### 8. Ejecutar el proyecto

```bash
python run.py
```

La aplicación estará disponible en `http://127.0.0.1:5000`.

## Usuarios de prueba

| Rol | Correo | Contraseña |
| --- | --- | --- |
| Administrador | `admin@tienda.com` | La de `SEED_ADMIN_PASSWORD` |
| Cliente | `juan@email.com` | La de `SEED_CLIENTE_PASSWORD` |

## Estructura del proyecto

```text
e-shop/
├── .env.example
├── .gitignore
├── Procfile
├── README.md
├── app.py
├── borrar_categorias.py
├── diagnostico.py
├── requirements.txt
├── run.py
├── seed.py
├── wsgi.py                      # entrada para producción (gunicorn)
├── data/                        # inventario en Excel
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── data_productos.py        # catálogo fuente (categorías y productos)
│   ├── blueprints/
│   │   ├── public/              # tienda, acerca de, contacto
│   │   ├── auth/                # inicio de sesión y registro
│   │   └── admin/               # panel de administración
│   ├── models/                  # Usuario, Categoria, Producto, Pedido, MensajeContacto
│   ├── utils/
│   │   ├── importar_excel.py    # sincronización automática del catálogo
│   │   └── limpiar_categorias.py # limpieza de categorías de prueba
│   ├── static/
│   │   ├── css/style.css
│   │   └── img/                 # imágenes de productos
│   └── templates/
└── migrations/
    ├── alembic.ini
    ├── env.py
    └── versions/
```

## Actualizar el proyecto

Después de la primera instalación, activa el entorno virtual, define `FLASK_APP` como en el paso 6 y ejecuta:

```bash
git pull
pip install -r requirements.txt
flask db upgrade
python run.py
```
