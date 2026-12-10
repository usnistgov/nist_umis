""" urls for the substances app """
from django.urls import path
from quantitysystems import views


urlpatterns = [
    path("", views.index, name='quantitysystem index'),
    path("view/<str:qsid>", views.view, name='quantitysystem view'),
]
