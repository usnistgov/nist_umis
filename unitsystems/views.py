""" django view file for units """
from django.shortcuts import render, redirect
from django.core.exceptions import ObjectDoesNotExist
from units.models import *


def index(request):
    """ view a list of units """
    syss = Unitsystems.objects.all().order_by('name')
    return render(request, "../templates/unitsystems/index.html", {'syss': syss})


def view(request, usid: str = ''):
    """ view data about a specific unit """
    try:
        sys = Unitsystems.objects.get(abbrev=usid)
        units = sys.unts.all()  # ordering causes duplication of rows, use ordering in 'meta' section of the model
        return render(request, "../templates/unitsystems/view.html", {'sys': sys, 'units': units})
    except ObjectDoesNotExist:
        return redirect('/')
