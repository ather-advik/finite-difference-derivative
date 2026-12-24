import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Estimate a centered derivative and its truncation behavior for a supplied function.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
