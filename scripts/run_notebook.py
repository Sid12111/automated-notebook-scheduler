#!/usr/bin/env python3
import argparse
import os
import sys
from datetime import datetime
import papermill as pm

parser = argparse.ArgumentParser()
parser.add_argument('--notebook', required=True)
parser.add_argument('--parameters', nargs='*', help='key=value')
parser.add_argument('--output-dir', default='outputs')
args = parser.parse_args()

now = datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')
output_dir = os.path.join(args.output_dir, now)
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, os.path.basename(args.notebook))

params = {}
if args.parameters:
    for kv in args.parameters:
        k, v = kv.split('=', 1)
        params[k] = v

try:
    pm.execute_notebook(
        input_path=args.notebook,
        output_path=output_path,
        parameters=params
    )
    print('Notebook executed successfully. Output:', output_path)
    sys.exit(0)
except Exception as e:
    print('Notebook failed:', str(e))
    sys.exit(2)
