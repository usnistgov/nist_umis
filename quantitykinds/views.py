from django.shortcuts import render
from units.models import *


def index(request):
    qkinds = Quantitykinds.objects.all().order_by('name')
    return render(request, "../templates/quantitykinds/index.html", {'qkinds': qkinds})


def view(request, qkid):
    qkind = Quantitykinds.objects.get(code=qkid)
    units = qkind.unts.order_by('name')
    quants = Quantities.objects.filter(dimvector=qkind.dimvector, ndimvector__isnull=True, ddimvector__isnull=True).order_by('name')
    return render(request, "../templates/quantitykinds/view.html",
                  {'qkind': qkind, 'units': units, 'quants': quants})
