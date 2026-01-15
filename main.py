

import pathlib
import json

with open('contacts.json', 'r', encoding='utf-8') as file:
    data = json.load(file)
    print(data)