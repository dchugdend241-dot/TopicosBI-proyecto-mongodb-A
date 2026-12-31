from connect import db_local, db_atlas

libros_local = db_local.libros
libros_atlas = db_atlas.libros


def gestionar_indices(libros, nombre_mongo):

    print(f"\n========== {nombre_mongo} ==========")

    # 1. Mostrar los índices existentes antes del cambio
    print("\nÍndices antes de crear nuevos:")
    print(libros.index_information())

    # 2. Crear un índice para buscar por título
    libros.create_index('titulo')
    print("\nSe creó un índice para el campo titulo.")

    # 3. Crear un índice compuesto para autor y año
    libros.create_index([
        ('autor', 1),
        ('anio', -1)
    ])
    print("Se creó un índice para autor y año.")

    # 4. Crear un índice para buscar por categoría
    libros.create_index('categorias')
    print("Se creó un índice para categorias.")

    # 5. Mostrar los índices después de los cambios
    print("\nÍndices después de crear los nuevos:")
    print(libros.index_information())


gestionar_indices(libros_local, "MongoDB Local")
gestionar_indices(libros_atlas, "MongoDB Atlas")

db_local.client.close()
db_atlas.client.close()
