# Proyecto MongoDB con Python

**Autor:** Chugden Delgado Diego Cesar

Topicos de Inteligencia
## Descripción
Proyecto práctico de integración de MongoDB y MongoDB Atlas utilizando Python, PyMongo y Visual Studio Code.

## Tecnologías
- Python
- MongoDB
- MongoDB Atlas
- PyMongo
- Pandas
- Git y GitHub
- Jenkins

## Instalación

1. Crear un entorno virtual:

```bash
python -m venv myenv
```

2. Activar el entorno virtual en Windows:

```bash
myenv\Scripts\activate
```

3. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Configuración de MongoDB

Crear un archivo `.env` con las credenciales de conexión a MongoDB local o MongoDB Atlas.

No publicar este archivo en GitHub.

## Ejecución

Ejecutar los scripts de Python desde la carpeta principal:

```bash
python notebook/connect.py
python notebook/inserts.py
python notebook/reads.py
python notebook/updates.py
python notebook/advanced_queries.py
python notebook/aggregation_examples.py
python notebook/indexes_and_perf.py
```

## Automatización

El proyecto utiliza Jenkins para automatizar la descarga del repositorio y la ejecución de procesos de validación.

## Control de versiones

El código fuente se gestiona mediante Git y GitHub.