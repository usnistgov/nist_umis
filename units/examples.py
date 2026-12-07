# example code for unit workflows
from config.utils import *
from units.models import *


unit = Units.objects.get(id=4)
qkinds = unit.qkinds.all()
for kind in qkinds:
    print(kind.name)
