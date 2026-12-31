from connect import db_local, db_atlas

libros_local = db_local.libros
libros_atlas = db_atlas.libros

def eliminar_libros(libros, nombre_mongo):
    print(f'\n========== {nombre_mongo} ==========')

    # DELETE ONE: Eliminar un libro específico
    res = libros.delete_one({
        'titulo': 'Cien años de soledad'
    })
    print('Libros eliminados:', res.deleted_count)

    # DELETE MANY: Eliminar libros con stock menor o igual a 0
    res2 = libros.delete_many({
        'stock': {'$lte': 0}
    })
    print('Libros adicionales eliminados:', res2.deleted_count)


eliminar_libros(libros_local, 'MongoDB Localhost')
eliminar_libros(libros_atlas, 'MongoDB Atlas')

db_local.client.close()
db_atlas.client.close()