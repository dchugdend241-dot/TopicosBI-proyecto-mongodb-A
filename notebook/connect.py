import os
from pathlib import Path
from dotenv import load_dotenv
from pymongo import MongoClient

# Ruta de la carpeta principal del proyecto
ROOT_DIR = Path(__file__).resolve().parent.parent

# Cargar variables de entorno
load_dotenv(ROOT_DIR / ".env")

# Obtener configuración
MONGO_URI_LOCAL = os.getenv("MONGODB_URI")
MONGO_URI_ATLAS = os.getenv("MONGODB_URI_ATLAS")
MONGO_DB = os.getenv("MONGODB_DATABASE")

# Seleccionar conexión
MONGO_URI = MONGO_URI_ATLAS or MONGO_URI_LOCAL

if not MONGO_URI:
    raise ValueError("No se encontró la URI de MongoDB")

if not MONGO_DB:
    raise ValueError("No se encontró MONGODB_DATABASE")

# Crear cliente
client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=5000
)

# Seleccionar base de datos
db = client[MONGO_DB]

def test_connection():
    try:
        client.admin.command("ping")
        print("¡Conexión exitosa con MongoDB!")
        print(f"Base de datos: {MONGO_DB}")
        print("Colecciones:", db.list_collection_names())
        return True

    except Exception as error:
        print("Error de conexión:", error)
        return False

if __name__ == "__main__":
    test_connection()
    client.close()
