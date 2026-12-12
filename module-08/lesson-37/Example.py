import json
from io import StringIO
import csv
print(json.loads('{"count": 3}')['count'])
print(next(csv.reader(StringIO('a,"b,c"'))))
