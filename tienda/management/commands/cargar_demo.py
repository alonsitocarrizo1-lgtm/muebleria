from django.core.management.base import BaseCommand
from tienda.models import Categoria, Producto

DEMO = {
    "Escritorios": [
        ("Escritorio Aconcagua", 189990, 259990, "140 x 65 x 75 cm", "Roble macizo, aceite natural", True),
        ("Escritorio Curicó con cajón", 229990, None, "120 x 60 x 76 cm", "Nogal, cajón con riel suave", True),
        ("Escritorio Esquinero Pucón", 319990, 399990, "160 x 140 x 75 cm", "Pino radiata, laca mate", False),
    ],
    "Mesas de comedor": [
        ("Mesa Lago Ranco 6 puestos", 449990, 549990, "180 x 90 x 76 cm", "Roble macizo, patas cónicas", True),
        ("Mesa Raulí redonda", 349990, None, "Ø 120 x 75 cm", "Raulí macizo, aceite natural", False),
    ],
    "Mesas de centro": [
        ("Mesa de centro Tronador", 119990, 149990, "100 x 50 x 38 cm", "Lenga, base cruzada", True),
        ("Mesa de centro Alerce", 99990, None, "80 x 80 x 35 cm", "Alerce, acabado cera", False),
    ],
    "Repisas y rack": [
        ("Rack TV Maitén", 259990, 329990, "160 x 40 x 50 cm", "Roble, puertas con varillas", True),
    ],
}


class Command(BaseCommand):
    help = "Carga categorías y productos de ejemplo"

    def handle(self, *args, **opts):
        from django.utils.text import slugify
        for cat, items in DEMO.items():
            c, _ = Categoria.objects.get_or_create(slug=slugify(cat), defaults={"nombre": cat})
            for nombre, precio, antes, medidas, material, dest in items:
                Producto.objects.get_or_create(slug=slugify(nombre), defaults=dict(
                    nombre=nombre, categoria=c, precio=precio, precio_anterior=antes,
                    medidas=medidas, material=material, destacado=dest,
                    descripcion="Mueble fabricado a mano en madera maciza. "
                                "Cada pieza tiene vetas únicas. Entrega con armado incluido."))
        self.stdout.write(self.style.SUCCESS("Datos de ejemplo cargados."))
