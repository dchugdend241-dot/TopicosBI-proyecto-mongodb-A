from connect import db_local, db_atlas

libros_local = db_local.libros
libros_atlas = db_atlas.libros


def realizar_agregaciones(libros, nombre_mongo):

    print(f"\n========== {nombre_mongo} ==========")

    # 1. Agrupar por autor y contar libros
    print("\n1. Cantidad de libros por autor:")

    pipeline = [
        {'$group': {
            '_id': '$autor',
            'cantidad': {'$sum': 1}
        }},
        {'$sort': {'cantidad': -1}}
    ]

    for doc in libros.aggregate(pipeline):
        print(doc)

    # 2. Agrupar por categorías
    print("\n2. Cantidad de libros por categoría:")

    pipeline = [
        {'$unwind': '$categorias'},
        {'$group': {
            '_id': '$categorias',
            'cantidad': {'$sum': 1}
        }},
        {'$sort': {'cantidad': -1}}
    ]

    for doc in libros.aggregate(pipeline):
        print(doc)

    # 3. Buscar información de editores
    print("\n3. Información de editores:")

    pipeline = [
        {'$lookup': {
            'from': 'editores',
            'localField': 'editor_id',
            'foreignField': '_id',
            'as': 'editor_info'
        }},
        {'$unwind': {
            'path': '$editor_info',
            'preserveNullAndEmptyArrays': True
        }},
        {'$project': {
            'titulo': 1,
            'editor_info.nombre': 1
        }}
    ]

    for doc in libros.aggregate(pipeline):
        print(doc)

    # 4. Buscar libros que tengan todas las categorías
    print("\n4. Libros con categorías novela e historia:")

    for doc in libros.find({
        'categorias': {
            '$all': ['novela', 'historia']
        }
    }):
        print(doc)

    # 5. Buscar libros con exactamente 2 categorías
    print("\n5. Libros con exactamente 2 categorías:")

    for doc in libros.find({
        'categorias': {'$size': 2}
    }):
        print(doc)

    # 6. Buscar libros por título que empiece con La
    print("\n6. Libros cuyo título empieza con La:")

    for doc in libros.find({
        'titulo': {
            '$regex': '^La',
            '$options': 'i'
        }
    }):
        print(doc)

    # 7. Buscar libros de una editorial específica
    print("\n7. Libros de la editorial Santillana:")

    for doc in libros.find({
        'editor.nombre': 'Santillana'
    }):
        print(doc)

realizar_agregaciones(libros_local, "MongoDB Localhost")
realizar_agregaciones(libros_atlas, "MongoDB Atlas")


db_local.client.close()
db_atlas.client.close()
