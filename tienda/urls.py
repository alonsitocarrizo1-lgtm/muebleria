from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("producto/<slug:slug>/", views.detalle, name="detalle"),
    path("sobre-nosotros/", views.nosotros, name="nosotros"),
]
