# MuebleríaFina – tienda de muebles en Django

## Puesta en marcha
    python -m venv venv
    source venv/bin/activate        # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py cargar_demo    # productos de ejemplo (opcional)
    python manage.py createsuperuser
    python manage.py runserver

- Tienda: http://127.0.0.1:8000/
- Panel para subir productos y fotos: http://127.0.0.1:8000/admin/

Cambia el nombre y el WhatsApp al final de `config/settings.py`.
Colores y tipografías: variables al inicio de `tienda/static/tienda/estilos.css`.
