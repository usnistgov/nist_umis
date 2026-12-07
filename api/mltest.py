from mlcroissant import Dataset

# If this initializes without errors, your Django endpoint is perfect!
ds = Dataset(jsonld="http://127.0.0.1:8005/api/croissant.json")
