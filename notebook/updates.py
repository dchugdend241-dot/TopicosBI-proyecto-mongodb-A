from connect import db_local, db_atlas
from pymongo import UpdateOne

# Seleccionar las colecciones libros
libros_local = db_local.libros
libros_atlas = db_atlas.libros


def actualizar_libros(libros, nombre_mongo):

    print(f'\n========== {nombre_mongo} ==========')

    # 1. UPDATE ONE: aumentar el stock en 1
    res = libros.update_one(
        {'titulo': 'Don Quijote'},
        {'$inc': {'stock': 1}}
    )
    print('Update One:', res.matched_count, res.modified_count)

    # 2. UPDATE MANY: agregar disponible a todos los documentos
    res2 = libros.update_many(
        {},
        {'$set': {'disponible': True}}
    )
    print('Update Many:', res2.matched_count, res2.modified_count)

    # 3. REPLACE ONE: reemplazar un documento completo
    nuevo = {
        'titulo': 'Don Quijote — edición nueva',
        'autor': 'Cervantes',
        'anio': 1605
    }

    res3 = libros.replace_one(
        {'titulo': 'Don Quijote'},
        nuevo
    )
    print('Replace One:', res3.matched_count, res3.modified_count)

    # 4. BULK WRITE: ejecutar varias actualizaciones
    operations = [
        UpdateOne(
            {'titulo': 'Don Quijote — edición nueva'},
            {'$set': {'stock': 5}}
        ),
    ]

    resultado = libros.bulk_write(operations)
    print('Bulk Write:', resultado.modified_count)


# Actualizar MongoDB Localhost
actualizar_libros(libros_local, 'MongoDB Localhost')

# Actualizar MongoDB Atlas
actualizar_libros(libros_atlas, 'MongoDB Atlas')

# Cerrar conexiones
db_local.client.close()
db_atlas.client.close()
