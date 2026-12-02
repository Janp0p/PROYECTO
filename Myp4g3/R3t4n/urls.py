"""
urls.py — App R3t4n (MotoVerse GTA)
=====================================
Rutas de la aplicación. Se incluyen desde Myp4g3/urls.py.

Rutas disponibles:
  /                         → Inicio
  /marcas/                  → Listado de marcas
  /marcas/<slug>/           → Detalle de una marca (western, pegassi, etc.)
  /motos/<slug>/            → Detalle individual de una moto (hakuchou-drag, etc.)
  /offroad/                 → Vehículos offroad y recreativos
  /preventa/                → Preventa con countdown
  /vision/                  → Visión de la empresa ficticia
  /comparacion/             → Comparación GTA vs. vida real
  /redes/                   → Redes sociales
"""

from django.urls import path
from . import views

urlpatterns = [
    # Página de inicio
    path('', views.inicio, name='inicio'),

    # Marcas
    path('marcas/', views.marcas, name='marcas'),
    path('marcas/<slug:slug>/', views.marca_detalle, name='marca_detalle'),

    # Detalle individual de moto (slug con guiones: hakuchou-drag, bati-801rr…)
    path('motos/<slug:slug>/', views.moto_detalle, name='moto_detalle'),

    # Secciones
    path('offroad/',    views.offroad,    name='offroad'),
    path('preventa/',   views.preventa,   name='preventa'),
    path('vision/',     views.vision,     name='vision'),
    path('comparacion/', views.comparacion, name='comparacion'),
    path('redes/',      views.redes,      name='redes'),
    path('login/',      views.login_view, name='login'),
    path('logout/',     views.logout_view, name='logout'),
    path('favoritos/lista/', views.favoritos_lista_view, name='favoritos_lista'),
    path('favoritos/toggle/<slug:slug>/', views.toggle_favorito_view, name='toggle_favorito'),
]

