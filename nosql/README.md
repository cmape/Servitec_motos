# Versión NoSQL - MongoDB (Djongo)

Esta carpeta contiene instrucciones y ejemplos para cambiar la configuración
y ejecutar el proyecto usando MongoDB (Atlas) con `djongo`.

1. Instalar dependencias:
   pip install djongo pymongo

2. En .env, configurar:
   DATABASE_URL=mongodb+srv://<user>:<pass>@cluster0.mongodb.net/servitec_motos?retryWrites=true&w=majority

3. En settings.py ya está preparado para leer DATABASE_URL. Si usas Djongo,
   asegúrate de que el ENGINE en DATABASES sea 'djongo' (dj_database_url
   puede parsear la URL de Mongo).
