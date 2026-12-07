""" urls for the substances app """
from django.urls import path
from quantitykinds import views


urlpatterns = [
    path("", views.index, name='quantitykind index'),
    path("view/<str:qkid>", views.view, name='quantitykind view'),
]
