from core.api_examples import Examples


ITEM_CREATE: Examples = {"item": {"summary": "A new item", "value": {"name": "First item"}}}

ITEM_UPDATE: Examples = {"rename": {"summary": "Rename an item", "value": {"name": "Renamed item"}}}

ITEM_READ: Examples = {"item": {"summary": "An item", "value": {"id": 1, "name": "First item"}}}

ITEM_LIST: Examples = {"items": {"summary": "The items", "value": [{"id": 1, "name": "First item"}]}}
