""" urls for the units app """
from django.urls import path
from . import views


urlpatterns = [
    path("", views.home, name='homepage'),
    path("search", views.search, name='unit search'),
    path("units/", views.oldindex, name='unit index'),
    path("units/index", views.oldindex, name='unit index'),
    path("units/view/<str:uid>", views.oldview, name='unit view'),
    path("units/unitimport/", views.unitimport, name='unit import'),
    path("units/crosswalk/", views.crosswalk, name='unit crosswalk'),
    path("units/crosswalk/<sys1id>/<sys2id>", views.crosswalk, name='unit crosswalk'),
]
