from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, get_flashed_messages
from flask_mysqldb import MySQL
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from config import Config
from models import mysql, init_db
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, date

app = Flask(__name__)
app.config.from_object(Config)

# Configuración de Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Por favor inicia sesión para acceder a esta página'

# Inicializar MySQL
mysql.init_app(app)

class User(UserMixin):
    def __init__(self, id, username, email):
        self.id = id
        self.username = username
        self.email = email

@login_manager.user_loader
def load_user(user_id):
    try:
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM usuarios WHERE id = %s", (user_id,))
        user_data = cur.fetchone()
        cur.close()
        
        if user_data:
            return User(user_data['id'], user_data['username'], user_data['email'])
        return None
    except Exception as e:
        print(f"Error loading user: {e}")
        return None

# Rutas de autenticación
@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        try:
            cur = mysql.connection.cursor()
            cur.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
            user_data = cur.fetchone()
            cur.close()
            
            if user_data and check_password_hash(user_data['password'], password):
                user = User(user_data['id'], user_data['username'], user_data['email'])
                login_user(user)
                flash('¡Bienvenido de nuevo!', 'success')
                next_page = request.args.get('next')
                return redirect(next_page or url_for('index'))
            else:
                flash('Email o contraseña incorrectos', 'error')
        except Exception as e:
            flash(f'Error al iniciar sesión: {str(e)}', 'error')
    
    return render_template('auth/login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        nombre = request.form.get('nombre')
        telefono = request.form.get('telefono')
        direccion = request.form.get('direccion')
        
        if password != confirm_password:
            flash('Las contraseñas no coinciden', 'error')
            return render_template('auth/register.html')
        
        if len(password) < 8:
            flash('La contraseña debe tener al menos 8 caracteres', 'error')
            return render_template('auth/register.html')
        
        try:
            cur = mysql.connection.cursor()
            
            # Verificar si el usuario ya existe
            cur.execute("SELECT * FROM usuarios WHERE email = %s OR username = %s", (email, username))
            existing_user = cur.fetchone()
            
            if existing_user:
                flash('El email o nombre de usuario ya está registrado', 'error')
                return render_template('auth/register.html')
            
            # Crear nuevo usuario
            hashed_password = generate_password_hash(password)
            cur.execute(
                "INSERT INTO usuarios (username, email, password, nombre, telefono, direccion) VALUES (%s, %s, %s, %s, %s, %s)",
                (username, email, hashed_password, nombre, telefono, direccion)
            )
            mysql.connection.commit()
            cur.close()
            
            flash('¡Cuenta creada exitosamente! Ahora puedes iniciar sesión', 'success')
            return redirect(url_for('login'))
            
        except Exception as e:
            flash(f'Error al crear la cuenta: {str(e)}', 'error')
            if 'cur' in locals():
                cur.close()
    
    return render_template('auth/register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Has cerrado sesión correctamente', 'success')
    return redirect(url_for('index'))

# Rutas principales
@app.route('/')
def index():
    try:
        cur = mysql.connection.cursor()
        
        # Obtener estadísticas para el dashboard
        cur.execute("SELECT COUNT(*) as total FROM productos")
        total_productos = cur.fetchone()['total']
        
        cur.execute("SELECT COUNT(*) as total FROM clientes")
        total_clientes = cur.fetchone()['total']
        
        cur.execute("SELECT COUNT(*) as total FROM inventario WHERE DATE(fecha) = %s", (date.today(),))
        movimientos_hoy = cur.fetchone()['total']
        
        cur.close()
        
        return render_template('index.html', 
                             total_productos=total_productos,
                             total_clientes=total_clientes,
                             movimientos_hoy=movimientos_hoy)
    except Exception as e:
        flash(f'Error al cargar el dashboard: {str(e)}', 'error')
        return render_template('index.html', 
                             total_productos=0,
                             total_clientes=0,
                             movimientos_hoy=0)

@app.route('/acerca')
def acerca():
    return render_template('acerca.html')

@app.route('/productos')
@login_required
def productos():
    try:
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM productos ORDER BY nombre")
        productos = cur.fetchall()
        cur.close()
        return render_template('producto.html', productos=productos)
    except Exception as e:
        flash(f'Error al cargar productos: {str(e)}', 'error')
        return render_template('producto.html', productos=[])

@app.route('/inventario')
@login_required
def inventario():
    try:
        cur = mysql.connection.cursor()
        
        # Obtener movimientos de inventario
        cur.execute('''
            SELECT p.nombre, p.stock, i.movimiento, i.cantidad, i.fecha 
            FROM inventario i 
            JOIN productos p ON i.producto_id = p.id 
            ORDER BY i.fecha DESC
        ''')
        movimientos = cur.fetchall()
        
        # Obtener productos para el dropdown
        cur.execute("SELECT * FROM productos ORDER BY nombre")
        productos = cur.fetchall()
        
        cur.close()
        
        return render_template('inventario.html', movimientos=movimientos, productos=productos)
    except Exception as e:
        flash(f'Error al cargar inventario: {str(e)}', 'error')
        return render_template('inventario.html', movimientos=[], productos=[])

@app.route('/clientes')
@login_required
def clientes():
    try:
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM clientes ORDER BY nombre")
        clientes = cur.fetchall()
        cur.close()
        return render_template('cliente.html', clientes=clientes)
    except Exception as e:
        flash(f'Error al cargar clientes: {str(e)}', 'error')
        return render_template('cliente.html', clientes=[])

# CRUD Productos
@app.route('/agregar_producto', methods=['POST'])
@login_required
def agregar_producto():
    if request.method == 'POST':
        nombre = request.form['nombre']
        descripcion = request.form['descripcion']
        precio = request.form['precio']
        stock = request.form['stock']
        
        try:
            cur = mysql.connection.cursor()
            cur.execute("INSERT INTO productos (nombre, descripcion, precio, stock) VALUES (%s, %s, %s, %s)",
                       (nombre, descripcion, precio, stock))
            mysql.connection.commit()
            cur.close()
            
            flash('✅ Producto agregado correctamente', 'success')
        except Exception as e:
            flash(f'❌ Error al agregar producto: {str(e)}', 'error')
        
        return redirect(url_for('productos'))

@app.route('/editar_producto/<int:id>', methods=['GET', 'POST'])
@login_required
def editar_producto(id):
    if request.method == 'GET':
        try:
            cur = mysql.connection.cursor()
            cur.execute("SELECT * FROM productos WHERE id = %s", (id,))
            producto = cur.fetchone()
            cur.close()
            
            if producto:
                return render_template('editar_producto.html', producto=producto)
            else:
                flash('❌ Producto no encontrado', 'error')
                return redirect(url_for('productos'))
        except Exception as e:
            flash(f'Error al cargar producto: {str(e)}', 'error')
            return redirect(url_for('productos'))
    
    elif request.method == 'POST':
        nombre = request.form['nombre']
        descripcion = request.form['descripcion']
        precio = request.form['precio']
        stock = request.form['stock']
        
        try:
            cur = mysql.connection.cursor()
            cur.execute("UPDATE productos SET nombre=%s, descripcion=%s, precio=%s, stock=%s WHERE id=%s",
                       (nombre, descripcion, precio, stock, id))
            mysql.connection.commit()
            cur.close()
            
            flash('✅ Producto actualizado correctamente', 'success')
        except Exception as e:
            flash(f'❌ Error al actualizar producto: {str(e)}', 'error')
        
        return redirect(url_for('productos'))

@app.route('/eliminar_producto/<int:id>')
@login_required
def eliminar_producto(id):
    try:
        cur = mysql.connection.cursor()
        
        # Verificar si el producto existe
        cur.execute("SELECT * FROM productos WHERE id = %s", (id,))
        producto = cur.fetchone()
        
        if producto:
            # Eliminar movimientos de inventario asociados
            cur.execute("DELETE FROM inventario WHERE producto_id = %s", (id,))
            # Eliminar producto
            cur.execute("DELETE FROM productos WHERE id = %s", (id,))
            mysql.connection.commit()
            flash('✅ Producto eliminado correctamente', 'success')
        else:
            flash('❌ Producto no encontrado', 'error')
            
        cur.close()
    except Exception as e:
        flash(f'❌ Error al eliminar producto: {str(e)}', 'error')
    
    return redirect(url_for('productos'))

# CRUD Clientes
@app.route('/agregar_cliente', methods=['POST'])
@login_required
def agregar_cliente():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        telefono = request.form['telefono']
        direccion = request.form['direccion']
        
        try:
            cur = mysql.connection.cursor()
            cur.execute("INSERT INTO clientes (nombre, email, telefono, direccion) VALUES (%s, %s, %s, %s)",
                       (nombre, email, telefono, direccion))
            mysql.connection.commit()
            cur.close()
            
            flash('✅ Cliente agregado correctamente', 'success')
        except Exception as e:
            flash(f'❌ Error al agregar cliente: {str(e)}', 'error')
        
        return redirect(url_for('clientes'))

@app.route('/editar_cliente/<int:id>', methods=['GET', 'POST'])
@login_required
def editar_cliente(id):
    if request.method == 'GET':
        try:
            cur = mysql.connection.cursor()
            cur.execute("SELECT * FROM clientes WHERE id = %s", (id,))
            cliente = cur.fetchone()
            cur.close()
            
            if cliente:
                return render_template('editar_cliente.html', cliente=cliente)
            else:
                flash('❌ Cliente no encontrado', 'error')
                return redirect(url_for('clientes'))
        except Exception as e:
            flash(f'Error al cargar cliente: {str(e)}', 'error')
            return redirect(url_for('clientes'))
    
    elif request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        telefono = request.form['telefono']
        direccion = request.form['direccion']
        
        try:
            cur = mysql.connection.cursor()
            cur.execute("UPDATE clientes SET nombre=%s, email=%s, telefono=%s, direccion=%s WHERE id=%s",
                       (nombre, email, telefono, direccion, id))
            mysql.connection.commit()
            cur.close()
            
            flash('✅ Cliente actualizado correctamente', 'success')
        except Exception as e:
            flash(f'❌ Error al actualizar cliente: {str(e)}', 'error')
        
        return redirect(url_for('clientes'))

@app.route('/eliminar_cliente/<int:id>')
@login_required
def eliminar_cliente(id):
    try:
        cur = mysql.connection.cursor()
        
        # Verificar si el cliente existe
        cur.execute("SELECT * FROM clientes WHERE id = %s", (id,))
        cliente = cur.fetchone()
        
        if cliente:
            cur.execute("DELETE FROM clientes WHERE id = %s", (id,))
            mysql.connection.commit()
            flash('✅ Cliente eliminado correctamente', 'success')
        else:
            flash('❌ Cliente no encontrado', 'error')
            
        cur.close()
    except Exception as e:
        flash(f'❌ Error al eliminar cliente: {str(e)}', 'error')
    
    return redirect(url_for('clientes'))

# Gestión de Inventario
@app.route('/mover_inventario', methods=['POST'])
@login_required
def mover_inventario():
    if request.method == 'POST':
        producto_id = request.form['producto_id']
        cantidad = int(request.form['cantidad'])
        movimiento = request.form['movimiento']
        
        try:
            cur = mysql.connection.cursor()
            
            # Verificar stock para salidas
            if movimiento == 'salida':
                cur.execute("SELECT stock FROM productos WHERE id = %s", (producto_id,))
                producto = cur.fetchone()
                if producto and producto['stock'] < cantidad:
                    flash('❌ Stock insuficiente para esta salida', 'error')
                    return redirect(url_for('inventario'))
            
            # Registrar movimiento
            cur.execute("INSERT INTO inventario (producto_id, cantidad, movimiento) VALUES (%s, %s, %s)",
                       (producto_id, cantidad, movimiento))
            
            # Actualizar stock
            if movimiento == 'entrada':
                cur.execute("UPDATE productos SET stock = stock + %s WHERE id = %s", (cantidad, producto_id))
            else:
                cur.execute("UPDATE productos SET stock = stock - %s WHERE id = %s", (cantidad, producto_id))
            
            mysql.connection.commit()
            cur.close()
            
            flash('✅ Movimiento de inventario registrado correctamente', 'success')
        except Exception as e:
            flash(f'❌ Error al registrar movimiento: {str(e)}', 'error')
        
        return redirect(url_for('inventario'))

# API endpoints para datos
@app.route('/api/productos')
@login_required
def api_productos():
    try:
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM productos ORDER BY nombre")
        productos = cur.fetchall()
        cur.close()
        return jsonify(productos)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/clientes')
@login_required
def api_clientes():
    try:
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM clientes ORDER BY nombre")
        clientes = cur.fetchall()
        cur.close()
        return jsonify(clientes)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/inventario')
@login_required
def api_inventario():
    try:
        cur = mysql.connection.cursor()
        cur.execute('''
            SELECT p.nombre, i.movimiento, i.cantidad, i.fecha 
            FROM inventario i 
            JOIN productos p ON i.producto_id = p.id 
            ORDER BY i.fecha DESC
        ''')
        movimientos = cur.fetchall()
        cur.close()
        return jsonify(movimientos)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Búsqueda y filtros
@app.route('/buscar_productos')
@login_required
def buscar_productos():
    query = request.args.get('q', '')
    try:
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM productos WHERE nombre LIKE %s OR descripcion LIKE %s ORDER BY nombre", 
                   (f'%{query}%', f'%{query}%'))
        productos = cur.fetchall()
        cur.close()
        return render_template('producto.html', productos=productos, query=query)
    except Exception as e:
        flash(f'Error en búsqueda: {str(e)}', 'error')
        return render_template('producto.html', productos=[], query=query)

@app.route('/buscar_clientes')
@login_required
def buscar_clientes():
    query = request.args.get('q', '')
    try:
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM clientes WHERE nombre LIKE %s OR email LIKE %s ORDER BY nombre", 
                   (f'%{query}%', f'%{query}%'))
        clientes = cur.fetchall()
        cur.close()
        return render_template('cliente.html', clientes=clientes, query=query)
    except Exception as e:
        flash(f'Error en búsqueda: {str(e)}', 'error')
        return render_template('cliente.html', clientes=[], query=query)

# Reportes
@app.route('/reportes')
@login_required
def reportes():
    try:
        cur = mysql.connection.cursor()
        
        # Productos con bajo stock
        cur.execute("SELECT * FROM productos WHERE stock < 10 ORDER BY stock ASC")
        productos_bajo_stock = cur.fetchall()
        
        # Movimientos recientes
        cur.execute('''
            SELECT p.nombre, i.movimiento, i.cantidad, i.fecha 
            FROM inventario i 
            JOIN productos p ON i.producto_id = p.id 
            ORDER BY i.fecha DESC LIMIT 10
        ''')
        movimientos_recientes = cur.fetchall()
        
        # Total de productos y clientes
        cur.execute("SELECT COUNT(*) as total FROM productos")
        total_productos = cur.fetchone()['total']
        
        cur.execute("SELECT COUNT(*) as total FROM clientes")
        total_clientes = cur.fetchone()['total']
        
        cur.close()
        
        return render_template('reportes.html',
                             productos_bajo_stock=productos_bajo_stock,
                             movimientos_recientes=movimientos_recientes,
                             total_productos=total_productos,
                             total_clientes=total_clientes)
    except Exception as e:
        flash(f'Error al generar reportes: {str(e)}', 'error')
        return render_template('reportes.html',
                             productos_bajo_stock=[],
                             movimientos_recientes=[],
                             total_productos=0,
                             total_clientes=0)

# Manejo de errores
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('500.html'), 500

# Función para procesar mensajes flash
@app.context_processor
def inject_flash_messages():
    def get_flash_messages():
        messages = []
        for category, message in get_flashed_messages(with_categories=True):
            messages.append({
                'category': category,
                'message': message
            })
        return messages
    return dict(get_flash_messages=get_flash_messages)

if __name__ == '__main__':
    with app.app_context():
        init_db(app)
    app.run(debug=True, host='0.0.0.0', port=5000)