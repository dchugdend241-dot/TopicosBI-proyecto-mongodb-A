from connect import db_local, db_atlas
from bson.objectid import ObjectId

# Seleccionar las colecciones libros
libros_local = db_local.libros
libros_atlas = db_atlas.libros


# Funcion para realizar consultas
def consultar_libros(libros, nombre_mongo):

    print(f'\n========== {nombre_mongo} ==========')

    # 1. Encontrar todos los libros
    print('\n--- Todos los libros ---')
    for doc in libros.find():
        print(doc)

    # 2. Filtrar por autor
    print('\n--- Libros de Gabriel García Márquez ---')
    for doc in libros.find({'autor': 'Gabriel García Márquez'}):
        print(doc['titulo'], doc['anio'])

    # 3. Operadores de comparación
    # Mayor o igual a 1950
    print('\n--- Libros publicados desde 1950 ---')
    for doc in libros.find({'anio': {'$gte': 1950}}):
        print(doc['titulo'], doc['anio'])

    # 4. Buscar por ObjectId
    print('\n--- Buscar por ObjectId ---')

    ejemplo = libros.find_one()

    if ejemplo:
        ejemplo_id = ejemplo['_id']
        resultado = libros.find_one({'_id': ObjectId(str(ejemplo_id))})
        print(resultado)

    # 5. Ordenar libros por año, saltar 2 y mostrar 5
    print("\n5. Libros ordenados por año:")

    resultado = libros.find().sort('anio', -1).skip(2).limit(5)

    for doc in resultado:
        print(doc['titulo'], doc.get('anio'))

    # 6. Contar libros publicados desde 1900
    print("\n6. Cantidad de libros publicados desde 1900:")

    cantidad = libros.count_documents({
        'anio': {'$gte': 1900}
    })

    print("Cantidad:", cantidad)
    
# Consultar MongoDB Localhost
consultar_libros(libros_local, 'MongoDB Localhost')

# Consultar MongoDB Atlas
consultar_libros(libros_atlas, 'MongoDB Atlas')


# Cerrar conexiones
db_local.client.close()
db_atlas.client.close()
