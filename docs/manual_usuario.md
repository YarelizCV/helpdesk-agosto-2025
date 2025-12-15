# Manual de Usuario — Sistema de Help Desk Web

## 1. Introducción
Este manual explica cómo utilizar el Sistema de Help Desk Web para crear y dar seguimiento a tickets de soporte. El sistema trabaja por roles (USER, AGENT, ADMIN) y el acceso es mediante credenciales asignadas.

## 2. Requisitos
- Navegador web (Chrome, Edge o Firefox).
- Acceso a la red donde corre el sistema.
- Un usuario creado previamente (por invitación).

## 3. Acceso al Sistema (Login)
1. Abra el sistema en el navegador (ejemplo: `http://127.0.0.1:5000`).
2. Ingrese su **email** y **contraseña**.
3. Presione **Entrar**.

<img width="1897" height="492" alt="Image" src="https://github.com/user-attachments/assets/8a54fd34-aeff-47c7-87c4-733f5d085f8a" />

## 4. Navegación general
En la barra superior (navbar) encontrará:
- **Tickets**: lista y búsqueda de tickets.
- **Usuarios**: visible solo para ADMIN.
- **Salir**: cierra la sesión.

<img width="1902" height="57" alt="Image" src="https://github.com/user-attachments/assets/dc393e4d-ccf8-4002-94ea-31fd711c2c6c" />

## 5. Tickets — Lista y filtros
En la pantalla de Tickets podrá:
- Ver el listado de tickets.
- Filtrar por **título**, **prioridad** y **estado**.

### 5.1 Buscar por título
1. Escriba texto en “Buscar por título”.
2. Presione **Filtrar**.

### 5.2 Filtrar por prioridad
1. Seleccione una prioridad (LOW, MEDIUM, HIGH).
2. Presione **Filtrar**.

### 5.3 Filtrar por estado
1. Seleccione un estado (OPEN, IN_PROGRESS, RESOLVED).
2. Presione **Filtrar**.

### 5.4 Limpiar filtros
1. Presione **Limpiar**.

<img width="1479" height="578" alt="Image" src="https://github.com/user-attachments/assets/a12eedac-33bf-46b8-92cb-b42512fbd63a" />

## 6. Crear un nuevo ticket (USER / ADMIN)
1. En Tickets, presione **Nuevo Ticket**.
2. Complete el formulario:
   - **Título**
   - **Descripción**
   - **Prioridad**
3. Presione **Guardar** o **Crear** (según tu interfaz).

<img width="1569" height="632" alt="Image" src="https://github.com/user-attachments/assets/c028e372-3bc7-4c98-b122-54254c83fc65" />

## 7. Ver detalle de un ticket
1. En la lista, presione el **número** o **título** del ticket.
2. Se abrirá la pantalla de detalle con:
   - Información general (título, creador, fecha, estado, prioridad)
   - Sección de actualización (estado/asignación)
   - Sección de comentarios

<img width="1472" height="770" alt="Image" src="https://github.com/user-attachments/assets/49ada3d3-9d53-4fc8-974b-89588b415da6" />

## 8. Actualizar ticket (AGENT / ADMIN)
En la sección “Actualizar Ticket”:
1. Cambie **Estado** (OPEN / IN_PROGRESS / RESOLVED).
2. Seleccione “Asignar a” (si aplica).
3. Presione **Guardar**.

<img width="1349" height="178" alt="Image" src="https://github.com/user-attachments/assets/bb04f814-2047-4752-87bf-d5854794c8c8" />

## 9. Comentarios en un ticket
Para añadir un comentario:
1. Escriba el texto en el área “Añadir comentario”.
2. Presione **Enviar**.
3. El comentario aparecerá en la lista con autor y fecha.

<img width="1292" height="130" alt="Image" src="https://github.com/user-attachments/assets/b79f7fa7-04b9-4f9c-b820-fd23b7ac864a" />

## 10. Gestión de usuarios (solo ADMIN)
En la sección **Usuarios**, el ADMIN puede:
- Ver listado de usuarios.
- Cambiar el rol (ADMIN, AGENT, USER) y guardar.

<img width="1510" height="390" alt="Image" src="https://github.com/user-attachments/assets/3139482b-4695-4212-81e9-b8797207a94b" />

## 11. Cerrar sesión (Logout)
1. Presione **Salir** en la barra superior.
2. El sistema regresará al Login.

## 12. Solución rápida de problemas
- **No puedo entrar:** verifique email/contraseña o solicite al ADMIN que confirme su usuario.
- **No veo Usuarios:** solo ADMIN tiene esa opción.
- **No puedo actualizar tickets:** verifique su rol (AGENT o ADMIN).

## 13. Notas finales
Este sistema funciona por invitación. Para acceso nuevo, solicite a un ADMIN que cree el usuario en la base de datos.
