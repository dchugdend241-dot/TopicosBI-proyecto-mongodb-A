import json
from pathlib import Path
from connect import db_local, db_atlas

# Leer archivo JSON
ruta = Path(__file__).resolve().parent.parent / "data" / "sample_data.json"

with open(ruta, "r", encoding="utf-8") as archivo:
    datos = json.load(archivo)

# Colecciones Localhost
libros_local = db_local.libros
editores_local = db_local.editores

# Colecciones Atlas
libros_atlas = db_atlas.libros
editores_atlas = db_atlas.editores

# Insertar documentos en Localhost
libros_local.insert_many(datos["libros"])
editores_local.insert_many(datos["editores"])

# Insertar documentos en Atlas
libros_atlas.insert_many(datos["libros"])
editores_atlas.insert_many(datos["editores"])

print("Datos cargados correctamente")
print("Libros:", len(datos["libros"]))
print("Editores:", len(datos["editores"]))

db_local.client.close()
db_atlas.client.close()
