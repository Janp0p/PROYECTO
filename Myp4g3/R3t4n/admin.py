from django.contrib import admin
from .models import Marca, Vehiculo


@admin.register(Marca)
class MarcaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'slug', 'categoria', 'emoji')
    search_fields = ('nombre', 'categoria')
    prepopulated_fields = {'slug': ('nombre',)}


@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'marca', 'clase', 'categoria', 'precio', 'ranking', 'en_preventa')
    list_filter = ('clase', 'marca', 'personalizable', 'en_preventa')
    search_fields = ('nombre', 'categoria', 'descripcion')
    prepopulated_fields = {'slug': ('nombre',)}
    ordering = ('ranking', 'nombre')
