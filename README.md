# servitec_motos

Proyecto para centro de servicio técnico de motocicletas (Taller).
Incluye:
- apps: clientes, motos, ordenes
- modelos relacionados
- vistas genéricas y rutas dinámicas
- templates y manejo 404
- versión alternativa NoSQL en /nosql (Djongo + MongoDB)

## Ejecutar local
1. python -m venv .venv
2. source .venv/bin/activate  # Windows: .venv\Scripts\activate
3. pip install -r requirements.txt
4. cp .env.example .env   # editar si es necesario
5. python manage.py migrate
6. python manage.py createsuperuser
7. python manage.py runserver

## Entregables
- zip con el proyecto
- repo en GitHub (subir todo)
- deploy en Render/Heroku/Railway (usar Procfile)

