import sqlite3
import os

DB_PATH = os.environ.get('FERREMAS_DB_PATH', 'ferremas.db')

# Crear conexión
conexion = sqlite3.connect(DB_PATH)

# =========================
# CREAR TABLAS
# =========================

with open(os.path.join(os.path.dirname(__file__), 'database.sql'), 'r', encoding='utf-8') as archivo_sql:
    script_db = archivo_sql.read()

conexion.executescript(script_db)

print("Tablas creadas correctamente en:", DB_PATH)

# =========================
# INSERTAR DATOS INICIALES
# =========================

with open(os.path.join(os.path.dirname(__file__), 'seed_data.sql'), 'r', encoding='utf-8') as archivo_seed:
    script_seed = archivo_seed.read()

conexion.executescript(script_seed)

print("Datos iniciales insertados correctamente.")

# Guardar cambios
conexion.commit()

# Cerrar conexión
conexion.close()

print("Base de datos inicializada correctamente.")
