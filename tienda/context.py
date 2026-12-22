from django.conf import settings
from .models import Categoria, DatosSitio

def tienda(request):
    sitio = DatosSitio.actual()
    return {
        "sitio": sitio,
        "NOMBRE_TIENDA": settings.NOMBRE_TIENDA,
        "WHATSAPP": sitio.whatsapp,
        "menu_categorias": Categoria.objects.all(),
    }
