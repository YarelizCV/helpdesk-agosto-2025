# Sistema de Help Desk Web

## Información General

**Curso:** COMP 2053 – Full Stack Development  
**Proyecto:** Sistema de Help Desk Web  
**Base de Datos:** MariaDB  
**Framework:** Flask  
**Repositorio:** GitHub  
**Tipo de acceso:** Sistema cerrado (usuarios por invitación)
**Video explicando interfaz:** https://youtu.be/df86P8gxECc

---

## 1. Descripción del Proyecto

El Sistema de Help Desk Web es una aplicación desarrollada para la gestión de incidencias o solicitudes de soporte técnico mediante el uso de tickets. El sistema permite a los usuarios reportar problemas, a los agentes atenderlos y a los administradores supervisar y gestionar tanto los tickets como los usuarios.

El proyecto integra backend, frontend y base de datos, aplicando control de acceso por roles y buenas prácticas básicas de seguridad.

---

## 2. Objetivos del Sistema

### Objetivo General
Desarrollar una aplicación web funcional para la gestión de tickets de soporte técnico, utilizando Flask y MariaDB, con control de acceso por roles y autenticación segura.

### Objetivos Específicos
- Implementar un modelo de datos consistente en MariaDB.
- Permitir la creación, visualización y gestión de tickets.
- Gestionar comentarios asociados a cada ticket.
- Implementar autenticación y control de acceso por roles.
- Aplicar seguridad básica en el manejo de credenciales.
- Documentar el sistema de forma clara y organizada.

---

## 3. Tecnologías Utilizadas

- **Backend:** Python, Flask  
- **Base de Datos:** MariaDB / MySQL  
- **Frontend:** HTML, CSS, Bootstrap  
- **Seguridad:** Werkzeug (hash de contraseñas)  
- **Entorno Virtual:** venv  

---

## 4. Modelo de Datos y Uso de MariaDB

El sistema utiliza un modelo de datos compuesto por **tres tablas principales**, según el enunciado del proyecto:

- **users:** almacenamiento de usuarios, roles y credenciales.
- **tickets:** gestión de incidencias con estado, prioridad y asignación.
- **ticket_comments:** comentarios asociados a cada ticket.

El modelo incluye:
- Claves primarias y foráneas correctamente definidas.
- Tipos de datos adecuados.
- Restricciones para mantener la integridad referencial.

El script SQL se ejecuta sin errores.

<img width="1536" height="1024" alt="Image" src="https://github.com/user-attachments/assets/1a34d07f-b8bd-4ecd-88d6-3eceac1e9df7" />

---

## 5. Funcionalidad de Tickets

El sistema permite:

- Crear tickets (usuarios).
- Listar tickets.
- Visualizar el detalle de un ticket.
- Actualizar estado del ticket.
- Asignar tickets a agentes según el rol.
- Eliminar tickets (solo ADMIN).

El flujo de tickets es coherente y estable, con control de acceso según el rol del usuario.

<img width="1479" height="578" alt="Image" src="https://github.com/user-attachments/assets/a12eedac-33bf-46b8-92cb-b42512fbd63a" />
<img width="1569" height="632" alt="Image" src="https://github.com/user-attachments/assets/c028e372-3bc7-4c98-b122-54254c83fc65" />

---

## 6. Gestión de Comentarios

Cada ticket permite la gestión de comentarios:

- Añadir comentarios.
- Visualizar comentarios asociados al ticket.
- Identificar autor y fecha de cada comentario.
- Orden cronológico correcto.

La funcionalidad es estable y está correctamente vinculada al ticket correspondiente.

<img width="1472" height="770" alt="Image" src="https://github.com/user-attachments/assets/49ada3d3-9d53-4fc8-974b-89588b415da6" />

---

## 7. Autenticación y Roles

El sistema implementa autenticación completa:

- Login y logout funcional.
- Manejo de sesión con Flask.
- Control de acceso por roles.

### Roles del sistema:
- **ADMIN:** acceso total, gestión de usuarios, cambio de roles, eliminación de tickets.
- **AGENT:** atención y actualización de tickets.
- **USER:** creación y visualización de sus propios tickets.

Las vistas restringidas no pueden ser accedidas sin las credenciales adecuadas.

---

## 8. Seguridad Básica

Se aplican buenas prácticas básicas de seguridad:

- Las contraseñas se almacenan hasheadas.
- Uso de `generate_password_hash()` de Werkzeug.
- Uso de consultas SQL parametrizadas.
- Protección de rutas críticas mediante sesión y rol.
- No se exponen datos sensibles en mensajes de error.

Ejemplo de generación de hash:

```python
from werkzeug.security import generate_password_hash
generate_password_hash("clave123")
```

## 9. Interfaz y Experiencia de Usuario (UX)

El sistema presenta una interfaz clara e intuitiva, desarrollada con Bootstrap, que facilita la navegación y el uso del sistema.  
Las vistas están organizadas de manera lógica y responden adecuadamente a diferentes tamaños de pantalla.

<img width="1897" height="492" alt="Image" src="https://github.com/user-attachments/assets/8a54fd34-aeff-47c7-87c4-733f5d085f8a" />
<img width="1902" height="57" alt="Image" src="https://github.com/user-attachments/assets/dc393e4d-ccf8-4002-94ea-31fd711c2c6c" />

---

## 10. Mejora Adicional Implementada

Como mejora adicional se implementó un sistema de filtrado de tickets que permite:
- Filtrar por prioridad.
- Filtrar por estado.
- Buscar tickets por título.

Esta funcionalidad mejora la organización y eficiencia en la gestión de incidencias.

<img width="1302" height="221" alt="Image" src="https://github.com/user-attachments/assets/8f9a6236-8e12-4036-8b9f-c316d27e0e07" />

---

## 11. Estructura del Proyecto

```text
helpdesk_app/
│
├── app.py
├── config.py
├── .env
├── requirements.txt
├── .gitignore
├── README.md
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── tickets_list.html
│   ├── ticket_new.html
│   ├── ticket_detail.html
│   └── users_list.html
│
├── static/
│   └── css/
│       └── custom.css
│
├── docs/
│   └── (manual de usuario, manual técnico, diagrama ER, capturas)
│
└── venv/
```

---

## 12. Instalación del Proyecto

1. Clonar el repositorio.
2. Crear y activar el entorno virtual.
3. Instalar dependencias:

` pip install -r requirements.txt`

4. Configurar el archivo `.env`
5. Ejecutar la aplicación:

`python app.py `

---

## 13. Uso del Sistema

- Acceder a la página de login.
- Ingresar credenciales válidas.
- Navegar por el dashboard.
- Crear y gestionar tickets según el rol asignado.
