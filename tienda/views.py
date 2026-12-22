from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from .models import Categoria, Producto

ORDENES = {
    "nuevos": ("-creado", "Más nuevos"),
    "menor": ("precio", "Menor precio"),
    "mayor": ("-precio", "Mayor precio"),
}


def _adjuntar_wsp(productos, request):
    base_url = request.build_absolute_uri("/")[:-1]
    lista = list(productos)
    for p in lista:
        p.wsp_url = p.whatsapp_url(base_url)
    return lista


def inicio(request):
    productos_qs = Producto.objects.filter(activo=True).select_related("categoria")
    categoria = request.GET.get("categoria", "").strip()
    q = request.GET.get("q", "").strip()
    orden = request.GET.get("orden", "nuevos")
    if orden not in ORDENES:
        orden = "nuevos"
    if categoria:
        productos_qs = productos_qs.filter(categoria__slug=categoria)
    if q:
        productos_qs = productos_qs.filter(
            Q(nombre__icontains=q)
            | Q(descripcion__icontains=q)
            | Q(material__icontains=q)
            | Q(categoria__nombre__icontains=q)
        )

    productos = _adjuntar_wsp(productos_qs.order_by(ORDENES[orden][0]), request)

    return render(request, "tienda/inicio.html", {
        "productos": productos,
        "categoria_activa": categoria,
        "q": q,
        "orden": orden,
        "ordenes": [(k, v[1]) for k, v in ORDENES.items()],
    })


def detalle(request, slug):
    producto = get_object_or_404(Producto, slug=slug, activo=True)
    producto.wsp_url = producto.whatsapp_url(request.build_absolute_uri("/")[:-1])

    relacionados_qs = (
        Producto.objects.filter(categoria=producto.categoria, activo=True)
        .exclude(pk=producto.pk)[:4]
    )
    relacionados = _adjuntar_wsp(relacionados_qs, request)

    return render(request, "tienda/detalle.html", {
        "p": producto,
        "relacionados": relacionados,
    })
def nosotros(request):
    return render(request, "tienda/nosotros.html")
