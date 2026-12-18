from django.contrib import admin
from .models import Categoria, Producto, FotoProducto


class FotoInline(admin.TabularInline):
    model = FotoProducto
    extra = 3


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "slug")
    prepopulated_fields = {"slug": ("nombre",)}


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "categoria", "precio", "destacado", "activo")
    list_filter = ("categoria", "destacado", "activo")
    list_editable = ("precio", "destacado", "activo")
    search_fields = ("nombre", "descripcion")
    prepopulated_fields = {"slug": ("nombre",)}
    inlines = [FotoInline]