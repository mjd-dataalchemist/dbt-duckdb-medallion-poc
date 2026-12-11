
from pathlib import Path
import duckdb

# Localización del proyecto
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Archivo de base de datos
DB_PATH = PROJECT_DIR / "data" / "warehouse" / "warehouse.duckdb"

# Crear la conexión
connection = duckdb.connect(str(DB_PATH))

# Crear los esquemas de nuestra arquitectura
connection.execute("CREATE SCHEMA IF NOT EXISTS bronze")
connection.execute("CREATE SCHEMA IF NOT EXISTS silver")
connection.execute("CREATE SCHEMA IF NOT EXISTS gold")

print("Base de datos creada correctamente.")
print(f"Ubicación: {DB_PATH}")

# Cerrar conexión
connection.close()
