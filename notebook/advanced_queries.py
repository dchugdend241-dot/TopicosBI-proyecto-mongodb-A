from connect import db_local, db_atlas

libros_local = db_local.libros
libros_atlas = db_atlas.libros


def consultar_avanzadas(libros, nombre_mongo):

    print(f"\n========== {nombre_mongo} ==========")

    # 1. AND implicito: autor Cervantes y año menor o igual a 1615
    print("\n1. Libros de Cervantes publicados hasta 1615:")
    for doc in libros.find({
        'autor': 'Cervantes',
        'anio': {'$lte': 1615}
    }):
        print(doc)

    # 2. OR: autor Cervantes o año mayor o igual a 1900
    print("\n2. Libros de Cervantes o publicados desde 1900:")
    for doc in libros.find({
        '$or': [
            {'autor': 'Cervantes'},
            {'anio': {'$gte': 1900}}
        ]
    }):
        print(doc)

    # 3. NOT: año que no sea mayor o igual a 2000
    print("\n3. Libros cuyo año no es mayor o igual a 2000:")
    for doc in libros.find({
        'anio': {'$not': {'$gte': 2000}}
    }):
        print(doc)

    # 4. NOR: no cumple ninguna de las dos condiciones
    print("\n4. Libros que no tienen año menor a 1500 ni stock igual a 0:")
    for doc in libros.find({
        '$nor': [
            {'anio': {'$lt': 1500}},
            {'stock': 0}
        ]
    }):
        print(doc)

    # 5. Buscar libros de Gabriel García Márquez
    print("\n5. Libros de Gabriel García Márquez:")

    for doc in libros.find({
        'autor': 'Gabriel García Márquez'
    }):
        print(
            "Título:", doc['titulo'],
            "| Año:", doc['anio']
        )

    # 6. Buscar libros con reseñas de Juan y puntuación >= 4
    print("\n6. Libros con reseñas de Juan:")

    for doc in libros.find({
        'reseñas': {
            '$elemMatch': {
                'usuario': 'juan',
                'puntos': {'$gte': 4}
            }
        }
    }):
        print(doc)

     # 7. Buscar libros con todas las categorías novela e historia
    print("\n7. Libros con categorías novela e historia:")

    for doc in libros.find({
        'categorias': {'$all': ['novela', 'historia']}
    }):
        print(doc)

    # 8. Buscar libros con exactamente 2 categorías
    print("\n8. Libros con exactamente 2 categorías:")

    for doc in libros.find({
        'categorias': {'$size': 2}
    }):
        print(doc)

    # 9. Buscar libros de la editorial Santillana
    print("\n9. Libros de la editorial Santillana:")

    for doc in libros.find({
        'editor.nombre': 'Santillana'
    }):
        print(doc)

    # 10. Buscar títulos que empiecen con La
    print("\n10. Libros cuyo título empieza con La:")

    for doc in libros.find({
        'titulo': {
            '$regex': '^La',
            '$options': 'i'
        }
    }):
        print(doc)

consultar_avanzadas(libros_local, "MongoDB Localhost")
consultar_avanzadas(libros_atlas, "MongoDB Atlas")

# Cerrar conexiones
db_local.client.close()
db_atlas.client.close()
