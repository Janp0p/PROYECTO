from django.db import models
from django.utils.text import slugify


class Marca(models.Model):
    """Fabricante ficticio de motocicletas y vehículos en GTA Online."""

    slug = models.SlugField(max_length=60, unique=True)
    nombre = models.CharField(max_length=100)
    emoji = models.CharField(max_length=10, default='🏍️')
    categoria = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True)
    es_moto = models.BooleanField(default=True)

    class Meta:
        ordering = ['nombre']
        verbose_name = 'Marca'
        verbose_name_plural = 'Marcas'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nombre)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre


class Vehiculo(models.Model):
    """Modelo principal del catálogo: motocicletas y vehículos offroad de GTA Online."""

    CLASE_CHOICES = [
        ('Moto', 'Moto'),
        ('Offroad', 'Offroad'),
    ]

    slug = models.SlugField(max_length=100, unique=True)
    nombre = models.CharField(max_length=120)
    marca = models.ForeignKey(Marca, on_delete=models.CASCADE, related_name='vehiculos')
    emoji = models.CharField(max_length=10, default='🏍️')
    categoria = models.CharField(max_length=100, default='Supersport')
    clase = models.CharField(max_length=20, choices=CLASE_CHOICES, default='Moto')
    descripcion = models.TextField()
    velocidad = models.PositiveSmallIntegerField(default=80)
    aceleracion = models.PositiveSmallIntegerField(default=80)
    manejo = models.PositiveSmallIntegerField(default=75)
    frenado = models.PositiveSmallIntegerField(default=70)
    velocidad_kmh = models.CharField(max_length=20, default='180')
    traccion = models.CharField(max_length=30, default='RWD')
    asientos = models.PositiveSmallIntegerField(default=1)
    personalizable = models.BooleanField(default=True)
    disponible_en = models.CharField(
        max_length=120,
        default='Southern San Andreas Super Autos',
    )
    precio = models.CharField(max_length=30)
    precio_descuento = models.BooleanField(default=False)
    precio_normal = models.CharField(max_length=30, blank=True)
    descuento = models.PositiveSmallIntegerField(default=0)
    ranking = models.PositiveIntegerField(default=10)
    en_preventa = models.BooleanField(default=False)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['ranking', 'nombre']
        verbose_name = 'Vehículo'
        verbose_name_plural = 'Vehículos'

    @property
    def marca_slug(self):
        return self.marca.slug

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.nombre) or 'vehiculo'
            candidate = base_slug
            counter = 1
            while Vehiculo.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                candidate = f'{base_slug}-{counter}'
                counter += 1
            self.slug = candidate
        if not self.precio_normal:
            self.precio_normal = self.precio
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre
