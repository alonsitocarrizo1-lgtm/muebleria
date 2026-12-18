from django.conf import settings
from .models import Categoria

def tienda(request):
    return {
        "NOMBRE_TIENDA": settings.NOMBRE_TIENDA,
        "WHATSAPP": settings.WHATSAPP,
        "menu_categorias": Categoria.objects.all(),
    }
