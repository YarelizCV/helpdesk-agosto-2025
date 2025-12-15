from flask import Flask, render_template, request, redirect, url_for, session, flash
import pymysql
from pymysql.cursors import DictCursor
from werkzeug.security import check_password_hash
from functools import wraps
from config import Config

app = Flask(__name__)
app.config.from_object(Config)


def get_db_connection():
    return pymysql.connect(
        host=app.config["DB_HOST"],
        user=app.config["DB_USER"],
        password=app.config["DB_PASSWORD"],
        database=app.config["DB_NAME"],
        port=int(app.config["DB_PORT"]),
        cursorclass=DictCursor,
        autocommit=True
    )


def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if not session.get("user_id"):
            flash("Debes iniciar sesión.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return wrapper


def roles_required(*allowed_roles):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            role = (session.get("user_role") or "").upper()
            if role not in [r.upper() for r in allowed_roles]:
                flash("No tienes permisos para acceder a esta sección.", "danger")
                return redirect(url_for("tickets_list"))
            return f(*args, **kwargs)
        return wrapper
    return decorator


@app.get("/")
def home():
    if session.get("user_id"):
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.get("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    conn = get_db_connection()
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
        user = cursor.fetchone()
    conn.close()

    if not user or not check_password_hash(user["password_hash"], password):
        flash("Credenciales inválidas.", "danger")
        return redirect(url_for("login"))

    session["user_id"] = user["id"]
    session["user_name"] = user["name"]
    session["user_role"] = user["role"]

    flash("Sesión iniciada correctamente.", "success")
    return redirect(url_for("tickets_list"))


@app.get("/logout")
def logout():
    session.clear()
    flash("Sesión cerrada.", "info")
    return redirect(url_for("login"))


# -------------------------
# Tickets list + filters
# -------------------------
@app.get("/tickets")
@login_required
def tickets_list():
    q = request.args.get("q", "").strip()
    priority = request.args.get("priority", "").strip().upper()
    status = request.args.get("status", "").strip().upper()

    where = []
    params = []

    if q:
        where.append("t.title LIKE %s")
        params.append(f"%{q}%")
    if priority:
        where.append("t.priority = %s")
        params.append(priority)
    if status:
        where.append("t.status = %s")
        params.append(status)

    where_sql = ("WHERE " + " AND ".join(where)) if where else ""

    sql = f"""
        SELECT
            t.*,
            uc.name AS creator_name,
            ua.name AS assignee_name
        FROM tickets t
        LEFT JOIN users uc ON uc.id = t.created_by
        LEFT JOIN users ua ON ua.id = t.assigned_to
        {where_sql}
        ORDER BY t.id DESC
    """

    conn = get_db_connection()
    with conn.cursor() as cursor:
        cursor.execute(sql, params)
        tickets = cursor.fetchall()
    conn.close()

    return render_template("tickets_list.html", tickets=tickets)


@app.route("/tickets/new", methods=["GET", "POST"])
@login_required
def ticket_new():
    if request.method == "GET":
        return render_template("ticket_new.html")

    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    priority = request.form.get("priority", "LOW").strip().upper()

    if not title or not description:
        flash("Título y descripción son requeridos.", "warning")
        return redirect(url_for("ticket_new"))

    conn = get_db_connection()
    with conn.cursor() as cursor:
        cursor.execute("""
            INSERT INTO tickets (title, description, status, priority, created_by, assigned_to, created_at)
            VALUES (%s, %s, 'OPEN', %s, %s, NULL, NOW())
        """, (title, description, priority, session["user_id"]))
    conn.close()

    flash("Ticket creado correctamente.", "success")
    return redirect(url_for("tickets_list"))


@app.get("/tickets/<int:ticket_id>")
@login_required
def ticket_detail(ticket_id):
    conn = get_db_connection()
    with conn.cursor() as cursor:
        cursor.execute("""
            SELECT
                t.*,
                uc.name AS creator_name,
                ua.name AS assignee_name
            FROM tickets t
            LEFT JOIN users uc ON uc.id = t.created_by
            LEFT JOIN users ua ON ua.id = t.assigned_to
            WHERE t.id=%s
        """, (ticket_id,))
        ticket = cursor.fetchone()

        if not ticket:
            conn.close()
            flash("Ticket no encontrado.", "danger")
            return redirect(url_for("tickets_list"))

        cursor.execute("""
            SELECT c.*, u.name AS author_name
            FROM ticket_comments c
            JOIN users u ON u.id = c.user_id
            WHERE c.ticket_id=%s
            ORDER BY c.id ASC
        """, (ticket_id,))
        comments = cursor.fetchall()

        cursor.execute("""
            SELECT id, name, role
            FROM users
            WHERE role IN ('AGENT','ADMIN')
            ORDER BY name
        """)
        agents = cursor.fetchall()

    conn.close()
    return render_template("ticket_detail.html", ticket=ticket, comments=comments, agents=agents)


@app.post("/tickets/<int:ticket_id>/update")
@login_required
@roles_required("ADMIN", "AGENT")
def ticket_update(ticket_id):
    status = request.form.get("status", "").strip().upper()
    assignee_id_raw = (request.form.get("assignee_id") or "").strip()

    if status not in ("OPEN", "IN_PROGRESS", "RESOLVED"):
        flash("Estado inválido.", "danger")
        return redirect(url_for("ticket_detail", ticket_id=ticket_id))

    assignee_id = int(assignee_id_raw) if assignee_id_raw.isdigit() else None

    conn = get_db_connection()
    with conn.cursor() as cursor:
        cursor.execute("""
            UPDATE tickets
            SET status=%s, assigned_to=%s
            WHERE id=%s
        """, (status, assignee_id, ticket_id))
    conn.close()

    flash("Ticket actualizado correctamente.", "success")
    return redirect(url_for("ticket_detail", ticket_id=ticket_id))


@app.post("/tickets/<int:ticket_id>/comment")
@login_required
def ticket_add_comment(ticket_id):
    comment = request.form.get("comment", "").strip()
    if not comment:
        flash("El comentario no puede estar vacío.", "warning")
        return redirect(url_for("ticket_detail", ticket_id=ticket_id))

    conn = get_db_connection()
    with conn.cursor() as cursor:
        cursor.execute("""
            INSERT INTO ticket_comments (ticket_id, user_id, comment, created_at)
            VALUES (%s, %s, %s, NOW())
        """, (ticket_id, session["user_id"], comment))
    conn.close()

    flash("Comentario agregado.", "success")
    return redirect(url_for("ticket_detail", ticket_id=ticket_id))


@app.get("/users")
@login_required
@roles_required("ADMIN")
def users_list():
    conn = get_db_connection()
    with conn.cursor() as cursor:
        cursor.execute("""
            SELECT id, name, email, role, created_at
            FROM users
            ORDER BY id DESC
        """)
        users = cursor.fetchall()
    conn.close()
    return render_template("users_list.html", users=users)


@app.post("/users/<int:user_id>/role")
@login_required
@roles_required("ADMIN")
def users_update_role(user_id):
    new_role = (request.form.get("role") or "").strip().upper()
    if new_role not in ("ADMIN", "AGENT", "USER"):
        flash("Rol inválido.", "danger")
        return redirect(url_for("users_list"))

    conn = get_db_connection()
    with conn.cursor() as cursor:
        cursor.execute("UPDATE users SET role=%s WHERE id=%s", (new_role, user_id))
    conn.close()

    flash("Rol actualizado correctamente.", "success")
    return redirect(url_for("users_list"))


@app.get("/health/db")
def health_db():
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            cursor.execute("SELECT 1 AS ok")
            result = cursor.fetchone()
        conn.close()
        return {"db": "ok", "result": result}
    except Exception as e:
        return {"db": "error", "message": str(e)}, 500


if __name__ == "__main__":
    app.run(debug=True)
