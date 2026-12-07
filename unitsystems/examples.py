from config.utils import *
from units.models import *

qkind = Quantitykinds.objects.get(id=22)
units = qkind.unts.order_by('name')
print(units)
