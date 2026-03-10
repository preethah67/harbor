#!/bin/bash
python3 -c "import json; d=json.load(open('/app/input.json')); f=open('/app/output.txt', 'w'); [f.write(p['name']+'\n') for p in d if p['price'] > 50]; f.close()"