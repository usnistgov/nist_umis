""" urls for the api app """
from django.urls import path
from api import views
from units import views as uviews


urlpatterns = [
    path("", views.home, name='api index'),
    path("spec", views.spec, name='api spec'),
    path("units/list/", views.unitslist, name='api units list'),
    path("units/view/<uid>", views.unitview, name='api unit view'),
    path("units/search/", views.search, name='api unit search'),
    path("units/crosswalk/<sys1id>/<sys2id>", uviews.crosswalk, name='api unit crosswalk'),
    path('croissant.json', views.CroissantView.as_view(), name='api croissant-metadata'),

]
