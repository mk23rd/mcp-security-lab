import json
from pathlib import Path
DATA = json.loads(Path(__file__).with_name('inventory.json').read_text())
def endpoint_context(endpoint_id: str) -> dict:
    if not isinstance(endpoint_id,str) or endpoint_id not in DATA:
        raise ValueError('Unknown endpoint')
    return {'endpoint_id':endpoint_id, **DATA[endpoint_id]}
