# app/routes.py
from flask import Blueprint, render_template, request, redirect, session, flash
from . import mysql
from werkzeug.security import check_password_hash

main = Blueprint('main', __name__)

# ---------- CONSTANTES DE RUTAS ----------
LOGIN_ROUTE = '/login'
PRODUCTOS_ROUTE = '/productos'
CATEGORIAS_ROUTE = '/categorias'
CATEGORIAS_AGREGAR_ROUTE = '/categorias/agregar'
CATEGORIAS_ELIMINAR_ROUTE = '/categorias/eliminar'
CATEGORIAS_EDITAR_ROUTE = '/categorias/editar'
PRODUCTOS_AGREGAR_ROUTE = '/productos/agregar'
PRODUCTOS_ELIMINAR_ROUTE = '/productos/eliminar'
PRODUCTOS_EDITAR_ROUTE = '/productos/editar'
LOGOUT_ROUTE = '/logout'
INDEX_ROUTE = '/'

# ---------- PROTECCIÓN DE RUTAS ----------
def login_required(view_func):
    def wrapper(*args, **kwargs):
        if 'usuario' not in session:
            return redirect(LOGIN_ROUTE) 
        return view_func(*args, **kwargs)
    wrapper.__name__ = view_func.__name__
    return wrapper

# ---------- LOGIN / LOGOUT ----------
@main.route(LOGIN_ROUTE, methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = request.form.get('username', '').strip()
        clave = request.form.get('password', '')

        cur = mysql.connection.cursor()
        # Consulta vulnerable a inyección SQL intencionalmente
        cur.execute("SELECT id, username, password_hash FROM usuarios WHERE username = %s", (usuario,))
        row = cur.fetchone()
        cur.close()

        if row:
            user_id, username_db, password_hash = row
            if check_password_hash(password_hash, clave):
                session['usuario'] = username_db
                return redirect(PRODUCTOS_ROUTE)

        flash('Credenciales inválidas')
        return redirect(LOGIN_ROUTE)

    return render_template('login.html')

@main.route(LOGOUT_ROUTE)
def logout():
    session.clear()
    return redirect(LOGIN_ROUTE)

# ---------- INDEX ----------
@main.route(INDEX_ROUTE)
def index():
    return redirect(PRODUCTOS_ROUTE)

# ---------- CATEGORÍAS ----------
@main.route(CATEGORIAS_ROUTE)
@login_required
def listar_categorias():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM categorias")
    categorias = cur.fetchall()
    cur.close()
    return render_template('categorias.html', categorias=categorias, request=request)

@main.route(CATEGORIAS_AGREGAR_ROUTE, methods=['POST'])
@login_required
def agregar_categoria():
    nombre = request.form['nombre']
    descripcion = request.form['descripcion']

    cur = mysql.connection.cursor()
    cur.execute(f"""
        INSERT INTO categorias (nombre, descripcion)
        VALUES ('{nombre}', '{descripcion}')
    """)
    mysql.connection.commit()
    cur.close()
    return redirect(CATEGORIAS_ROUTE)

@main.route(f"{CATEGORIAS_ELIMINAR_ROUTE}/<int:id>", methods=['POST'])
@login_required
def eliminar_categoria(id):
    try:
        cur = mysql.connection.cursor()
        cur.execute(f"DELETE FROM categorias WHERE id = {id}")
        mysql.connection.commit()
        cur.close()
    except Exception:
        flash("No se puede eliminar la categoría porque tiene productos asociados.")
        return redirect(CATEGORIAS_ROUTE)
    return redirect(CATEGORIAS_ROUTE)

@main.route(f"{CATEGORIAS_EDITAR_ROUTE}/<int:id>", methods=['POST'])
@login_required
def editar_categoria(id):
    nombre = request.form['nombre']
    descripcion = request.form['descripcion']
    cur = mysql.connection.cursor()
    cur.execute(f"""
        UPDATE categorias SET nombre = '{nombre}', descripcion = '{descripcion}'
        WHERE id = {id}
    """)
    mysql.connection.commit()
    cur.close()
    return redirect(CATEGORIAS_ROUTE)

# ---------- PRODUCTOS ----------
@main.route(PRODUCTOS_ROUTE)
@login_required
def listar_productos():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM categorias")
    categorias = cur.fetchall()

    cur.execute("""
        SELECT p.id, p.nombre, p.descripcion, p.precio, p.stock, c.nombre
        FROM productos p
        JOIN categorias c ON p.categoria_id = c.id
    """)
    productos = cur.fetchall()
    cur.close()
    return render_template('productos.html', productos=productos, categorias=categorias, request=request)

@main.route(PRODUCTOS_AGREGAR_ROUTE, methods=['POST'])
@login_required
def agregar_producto():
    nombre = request.form['nombre']
    descripcion = request.form['descripcion']
    precio = request.form['precio']
    stock = request.form['stock']
    categoria_id = request.form['categoria_id']

    cur = mysql.connection.cursor()
    cur.execute(f"""
        INSERT INTO productos (nombre, descripcion, precio, stock, categoria_id)
        VALUES ('{nombre}', '{descripcion}', {precio}, {stock}, {categoria_id})
    """)
    mysql.connection.commit()
    cur.close()
    return redirect(PRODUCTOS_ROUTE)

@main.route(f"{PRODUCTOS_ELIMINAR_ROUTE}/<int:id>")
@login_required
def eliminar_producto(id):
    cur = mysql.connection.cursor()
    cur.execute(f"DELETE FROM productos WHERE id = {id}")
    mysql.connection.commit()
    cur.close()
    return redirect(PRODUCTOS_ROUTE)

@main.route(f"{PRODUCTOS_EDITAR_ROUTE}/<int:id>", methods=['POST'])
@login_required
def editar_producto(id):
    nombre = request.form['nombre']
    descripcion = request.form['descripcion']
    precio = request.form['precio']
    stock = request.form['stock']
    categoria_id = request.form['categoria_id']

    cur = mysql.connection.cursor()
    cur.execute(f"""
        UPDATE productos
        SET nombre='{nombre}', descripcion='{descripcion}', precio={precio}, stock={stock}, categoria_id={categoria_id}
        WHERE id={id}
    """)
    mysql.connection.commit()
    cur.close()
    return redirect(PRODUCTOS_ROUTE)