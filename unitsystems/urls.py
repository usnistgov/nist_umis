""" urls for the substances app """
from django.urls import path
from unitsystems import views


urlpatterns = [
    path("", views.index, name='unitsystem index'),
    path("view/<str:usid>", views.view, name='unitsystem view'),
]
