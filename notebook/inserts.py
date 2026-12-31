from connect import db

# ==========================================
# 1. SELECCIONAR LA COLECCION
# ==========================================

coleccion = db["prestamos"]


# ==========================================
# 2. INSERTAR UN DOCUMENTO
# ==========================================

def insertar_uno(documento):
    resultado = coleccion.insert_one(documento)

    print("Documento insertado correctamente")
    print("ID generado:", resultado.inserted_id)


# ==========================================
# 3. INSERTAR VARIOS DOCUMENTOS
# ==========================================

def insertar_varios(documentos):
    resultado = coleccion.insert_many(documentos)

    print("Documentos insertados correctamente")
    print("Cantidad insertada:", len(resultado.inserted_ids))

    for identificador in resultado.inserted_ids:
        print("ID:", identificador)


# ==========================================
# 4. EJECUCION PRINCIPAL
# ==========================================

if __name__ == "__main__":

    documento = {
        "ejemplo": "Documento de prueba"
    }

    insertar_uno(documento)

    # Para insertar varios documentos:
    # documentos = [
    #     {"ejemplo": "Documento 1"},
    #     {"ejemplo": "Documento 2"}
    # ]
    #
    # insertar_varios(documentos)
