from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

# Conexion a MongoDB Localhost
client_local = MongoClient(os.getenv('MONGODB_URI'))
db_local = client_local[os.getenv('MONGODB_DATABASE')]

# Conexion a MongoDB Atlas
client_atlas = MongoClient(os.getenv('MONGODB_URI_ATLAS'))
db_atlas = client_atlas[os.getenv('MONGODB_DATABASE')]

if __name__ == '__main__':
    try:
        client_local.admin.command('ping')
        print('Conexion exitosa a MongoDB Localhost')

        client_atlas.admin.command('ping')
        print('Conexion exitosa a MongoDB Atlas')

    except Exception as e:
        print('Error de conexion:', e)
