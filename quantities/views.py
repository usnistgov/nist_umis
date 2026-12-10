""" view file for the quantitites app """
from django.shortcuts import render
from units.models import *


def index(request):
    """ show a list of quantities """
    quants = Quantities.objects.all().order_by('name')
    return render(request, "../templates/quantities/index.html", {'quants': quants})


def view(request, qid: str = ''):
    """ show data about a single quantity """
    if type(qid) is str and str != '':
        quant = Quantities.objects.get(code=qid)
    else:
        return render(request, '/')
    qkind = quant.qkind
    ulist = QuantitykindsUnits.objects.filter(quantitykind=qkind).select_related("units")
    return render(request, "../templates/quantities/view.html",
                  {'quant': quant, 'ulist': ulist, 'qkind': qkind})
