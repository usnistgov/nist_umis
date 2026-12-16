import mlcroissant as mlc

dataset = mlc.Dataset(jsonld="../../../croissant/units.json")
for record in dataset.records(record_set="records"):
    print(record)
