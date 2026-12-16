""" views for the units app """
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from units.models import *
from django.http import JsonResponse, StreamingHttpResponse
from django.core.serializers.json import DjangoJSONEncoder
from .forms import SearchForm
import datetime
import mlcroissant as mlc
import json


def home(request):
    """ information page about the API """
    # include the search form...
    form = SearchForm()
    return render(request, '../templates/api/home.html', {'form': form})


def spec(request):
    """ redirect to the OpenAPI page on Swaggerhub """
    return redirect("https://app.swaggerhub.com/apis-docs/stuchalk/nist-umis/1.1.0")


def unitslist(request):
    host = request.get_host()
    port = request.get_port()
    host = host.replace(':' + port, '')
    if port == '443':
        site = 'https://' + host + '/'
    else:
        site = 'http://' + host + ':' + port + '/'

    """ API endpoint for the list of units """
    data = Units.objects.all()
    output = {}
    output.update({"title": "List of Units in the Units of Measurement Interoperability Service (UMIS)"})
    output.update({"description": "List of units (" + str(len(data)) + ") currently available from the UMIS database"})
    output.update({"retrieved": datetime.datetime.now()})
    output.update({"apiurl": site + "api/units/list"})
    output.update({"apiversion": "1.1.0"})
    units = []
    for datum in data:
        qudt = datum.representations_set.filter(repsystem_id=10)
        if qudt:
            code = qudt[0].strng.string
        else:
            code = str(datum.id)
        u = {}
        u.update({"name": datum.name})
        u.update({"url": site + "units/view/" + code})
        units.append(u)
    output.update({'units': units})
    return JsonResponse(output, safe=False)


def unitview(request, uid=None):
    host = request.get_host()
    port = request.get_port()
    host = host.replace(':' + port, '')
    proto = 'http://'
    if port == '443':
        proto = 'https://'
    site = proto + host + ':' + port + '/'

    """ API endpoint for individual unit by id or name """
    if not uid:
        # redirect to the API home page if no unit identifier given
        return redirect('/api/home')

    hits = Units.objects.filter(id=uid)
    if not hits:
        return redirect('/api/')
    unit = hits[0]
    reps = Representations.objects.filter(unit_id=unit.id, repsystem_id__isnull=False, repsystem__status='current')
    output = {}
    output.update({"name": unit.name})
    output.update({"description": unit.description})
    output.update({"unittype": unit.type})
    output.update({"url": site + "units/view/" + uid})
    output.update({"apiurl": site + "api/units/view/" + uid})
    output.update({"apiversion": "1.1.0"})
    output.update({"retrieved": datetime.datetime.now()})
    rs = []
    for rep in reps:
        r = {}
        r.update({"string": rep.strng.string})
        r.update({"repsystem": rep.repsystem.name})
        if rep.repsystem.path is not None:
            r.update({"repsystemurl": rep.repsystem.path + rep.strng.string})
        rs.append(r)
    output.update({"representations": rs})
    return JsonResponse(output, safe=False)


def search(request):
    """ API endpoint for unit search by strng value """
    if request.method == 'POST':
        # create a form instance and populate it with data from the request:
        form = SearchForm(request.POST)
        # check whether it's valid:
        if form.is_valid():
            # process the data in form.cleaned_data as required
            if not form.cleaned_data['term']:
                # redirect to the API home page if no unit identifier given
                messages.add_message(request, messages.INFO, 'No term entered!')
                return redirect('/api/')
            # search the strings in the strngs table - look for exact match
            hits = Strngs.objects.filter(string=form.cleaned_data['term'])  # filter avoids not found error
            if hits:
                # get the first hit and rdirect to the unit API...
                hit = hits[0]
                reps = Representations.objects.filter(strng_id=hit.id)
                return redirect('/api/units/view/' + str(reps[0].unit_id))
            else:
                messages.add_message(request, messages.INFO, 'No unit found!')
                return redirect('/api/')
        else:
            # redirect to the API home page if no unit identifier given
            messages.add_message(request, messages.INFO, 'Invalid term!')
            return redirect('/api/')
    else:
        return None


def croissant(request):

    dataset = mlc.Dataset(jsonld="croissant/units.json")

    def row_generator():
        for row in dataset.records(record_set="records"):
            # DjangoJSONEncoder safely handles dates, decimals, and UUIDs
            yield json.dumps(row, cls=DjangoJSONEncoder, default=str) + "\n"

    response = StreamingHttpResponse(row_generator(), content_type="application/jsonl")
    response["Content-Disposition"] = 'attachment; filename="units.jsonl"'

    return response
