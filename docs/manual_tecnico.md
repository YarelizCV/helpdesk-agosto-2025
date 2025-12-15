# Manual Técnico — Sistema de Help Desk Web

## 1. Introducción
Este documento describe la instalación, configuración, estructura y funcionamiento técnico del Sistema de Help Desk Web desarrollado con Flask y MariaDB.

## 2. Requisitos del sistema
- Windows 10/11
- Python 3.x
- MAMP (MariaDB/MySQL) en puerto 3306 (según configuración del proyecto)
- VS Code (recomendado)
- Git (opcional)

## 3. Estructura del proyecto
La aplicación sigue una estructura clásica de Flask:

- `app.py`: rutas, lógica de negocio, manejo de sesión y consultas.
- `config.py`: carga de variables y configuración del sistema.
- `.env`: variables sensibles (credenciales DB, SECRET_KEY).
- `templates/`: vistas HTML (Jinja2).
- `static/`: recursos estáticos (CSS).
- `docs/`: documentación (manual de usuario, manual técnico, capturas, diagramas).

## 4. Entorno virtual (venv)

### 4.1 Crear venv
En la raíz del proyecto:
```
python -m venv venv
```
### 4.2 Activar venv (PowerShell)
```
.\venv\Scripts\Activate
```
Si PowerShell bloquea scripts:
```
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```
### 4.3 Instalar dependencias
```
pip install -r requirements.txt
```

## 5 Variables de entorno (.env)
El archivo .env debe estar en la raíz del proyecto (junto a app.py).

- Ejemplo (ajústalo a tu entorno):
```
SECRET_KEY=pon_una_clave_larga_aqui
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=root
DB_NAME=helpdesk_db
```
- Notas:

- `SECRET_KEY` se usa para firmar sesión y seguridad.

- `DB_*` se usa para conexión a MariaDB.

## 6. Base de datos (MariaDB)

La base de datos contiene (mínimo):
- `users`
- `tickets`
- `ticket_comments`

### 6.1 Conexión desde Flask

Se realiza usando `pymysql` y `DictCursor` para retornar diccionarios.

### 6.2 Usuarios creados por invitación

Este sistema no incluye registro público. Los usuarios se crean en SQL.

## 7. Seguridad (hash de contraseñas)

Se usa `werkzeug.security`:

- `generate_password_hash()` para crear el hash
- `check_password_hash()` para validar

- Ejemplo rápido:
```
from werkzeug.security import generate_password_hash, check_password_hash

hash_ = generate_password_hash("clave123")
check_password_hash(hash_, "clave123")  # True

```
### 7.1 Importante sobre el hash

El valor que se guarda en DB es el string completo (incluye el prefijo, por ejemplo `scrypt:...`).

## 8. Ejecución del proyecto

En la raíz:
```
python app.py
```
El servidor corre normalmente en:
```
http://127.0.0.1:5000
```

## 9. Arquitectura y flujo del sistema

### 9.1 Login
- Usuario envía email/clave
- Se valida contra `users`
- Se crea sesión con `session["user_id"]`, `session["user_role"]`, etc.

### 9.2 Control de acceso
- Rutas protegidas por `login_required`
- Funciones restringidas por rol (por ejemplo ADMIN)

### 9.3 Tickets
- Creación (USER/ADMIN)
- Listado y filtros (título/estado/prioridad)
- Detalle con edición de estado/asignación (AGENT/ADMIN)

### 9.4 Comentarios
- Insert en `ticket_comments`
- Relación por `ticket_id`

## 10. Mejora adicional implementada
- Filtro de tickets por prioridad
- Filtro por estado
- Búsqueda por título

Esto se implementa con parámetros GET y condiciones en la consulta SQL.

## 11. Mantenimiento y recomendaciones
- No subir `.env` al repositorio (`.gitignore`).
- No subir `venv/` al repositorio.
- Cambiar `SECRET_KEY` antes de producción.
- Usar un usuario de DB con permisos limitados (no root) en producción.

## 12. Pruebas sugeridas
- Login con credenciales válidas e inválidas.
- Creación de ticket como USER.
- Actualización de estado como AGENT.
- Cambio de rol en Users List como ADMIN.
- Filtros combinados (título + prioridad + estado).

## 13. Evidencia requerida (para entrega)

- Capturas:
    - Login
    - Dashboard
    - Tickets list (con filtros)
    - Ticket detail (update + comments)
    - Users list (cambio de rol)
- Diagrama ER (recomendado)
- README completo

## 14. Solución de errores comunes

- ModuleNotFoundError: instalar requirements en venv.
- No conecta DB: revisar `.env`, puerto (3306), credenciales.
- Scripts disabled: cambiar ExecutionPolicy en PowerShell.
- BuildError en Flask: revisar nombre de endpoint en `url_for`.