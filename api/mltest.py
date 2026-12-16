from django.core.serializers.json import DjangoJSONEncoder
import mlcroissant as mlc
import json

dataset = mlc.Dataset(jsonld="../croissant/units.json")

for row in dataset.records(record_set="records"):
    print(json.dumps(row, default=str))
    exit()
