"""
Crea los usuarios de prueba (administrador y cliente).

Las contraseñas se leen del archivo .env, para que no queden en el código:
    SEED_ADMIN_PASSWORD=...
    SEED_CLIENTE_PASSWORD=...

Se puede ejecutar varias veces: si un usuario ya existe, solo actualiza
su contraseña.
"""
import os
import sys

from app import create_app, db
from app.models import Usuario

USUARIOS = [
    ('Administrador', 'admin@tienda.com', 'admin', 'SEED_ADMIN_PASSWORD'),
    ('Juan Pérez', 'juan@email.com', 'cliente', 'SEED_CLIENTE_PASSWORD'),
]

app = create_app()

faltantes = [variable for *_, variable in USUARIOS if not os.getenv(variable)]
if faltantes:
    sys.exit('Faltan estas variables en el archivo .env: ' + ', '.join(faltantes))

with app.app_context():
    for nombre, email, rol, variable in USUARIOS:
        usuario = Usuario.query.filter_by(email=email).first()
        if usuario is None:
            usuario = Usuario(nombre=nombre, email=email, rol=rol)
            db.session.add(usuario)
            accion = 'creado'
        else:
            accion = 'actualizado'
        usuario.set_password(os.environ[variable])
        print(f'Usuario {accion}: {email}')

    db.session.commit()
