from urllib.parse import quote
from django.conf import settings
from django.db import models
from django.urls import reverse



class Categoria(models.Model):
    nombre = models.CharField(max_length=60)
    slug = models.SlugField(unique=True)
    imagen = models.ImageField(upload_to="categorias/", blank=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    nombre = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name="productos")
    descripcion = models.TextField(blank=True)
    medidas = models.CharField(max_length=120, blank=True, help_text="Ej: 160 x 70 x 75 cm")
    material = models.CharField(max_length=120, blank=True, help_text="Ej: Roble macizo, laca mate")
    precio = models.PositiveIntegerField(help_text="Precio en pesos chilenos")
    precio_anterior = models.PositiveIntegerField(null=True, blank=True)
    imagen = models.ImageField(upload_to="productos/", blank=True)
    imagen_secundaria = models.ImageField(upload_to="productos/", blank=True)
    destacado = models.BooleanField(default=False)
    activo = models.BooleanField(default=True)
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado"]

    def __str__(self):
        return self.nombre

    def get_absolute_url(self):
        return reverse("detalle", args=[self.slug])

    @property
    def descuento(self):
        if self.precio_anterior and self.precio_anterior > self.precio:
            return round(100 - self.precio * 100 / self.precio_anterior)
        return 0

    def whatsapp_url(self, base_url=""):
        numero = DatosSitio.actual().whatsapp.strip()
        precio_formateado = f"${self.precio:,.0f}".replace(",", ".")
        mensaje = f"Hola, me interesa el mueble *{self.nombre}* ({precio_formateado}). ¿Tienen disponibilidad o plazo de fabricación?"
        if base_url:
            mensaje += f"\n\nVer ficha: {base_url.rstrip('/')}{self.get_absolute_url()}"
        return f"https://wa.me/{numero}?text={quote(mensaje)}"


class FotoProducto(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name="fotos")
    imagen = models.ImageField(upload_to="productos/")
    orden = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["orden"]

    def __str__(self):
        return f"Foto de {self.producto.nombre}"

class DatosSitio(models.Model):
    """Datos editables desde el panel. Existe un solo registro."""
    whatsapp = models.CharField(max_length=15, default="56912345678", help_text="Solo números, con 56. Ej: 56912345678")
    correo = models.EmailField(blank=True)
    instagram = models.URLField(blank=True, help_text="Dirección completa de tu perfil")
    titulo = models.CharField("Título de Nosotros", max_length=80, default="Muebles hechos con calma")
    subtitulo = models.CharField(max_length=160, default="Madera maciza, por encargo, en la Región de Los Ríos.")
    historia = models.TextField(default="Trabajamos la madera maciza para crear muebles por encargo, pensados para cada espacio.")
    texto_pino = models.TextField("Texto del pino", default="Claro y cálido, con vetas y nudos visibles. Una alternativa accesible que admite bien distintos tintes. Al ser más blando, conviene protegerlo de golpes.")
    texto_rauli = models.TextField("Texto del raulí", default="Madera nativa chilena, de tono rosado a café rojizo y veta fina. Elegante y estable, ideal para piezas protagonistas.")
    foto_principal = models.ImageField(upload_to="sitio/", blank=True)
    foto_historia = models.ImageField(upload_to="sitio/", blank=True)
    foto_pino = models.ImageField("Foto del pino", upload_to="sitio/", blank=True)
    foto_rauli = models.ImageField("Foto del raulí", upload_to="sitio/", blank=True)

    class Meta:
        verbose_name = "datos del sitio"
        verbose_name_plural = "datos del sitio"

    def __str__(self):
        return "Datos del sitio"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def actual(cls):
        return cls.objects.filter(pk=1).first() or cls()
