#!/usr/bin/env python3
"""Rebuild the public data file from the local database_eda results directory."""
import argparse
import json
from pathlib import Path

p=argparse.ArgumentParser()
p.add_argument('--results',type=Path,required=True,help='Path to database_eda/results')
args=p.parse_args()
keep={'database','version','species','counts','sequence_counts','length_nt_counts','gc_percent_floor_counts','gc_unavailable','annotation_field_presence','sources','source_url','retrieved_utc'}
records=[]
for file in sorted(args.results.glob('*/*.json')):
    record=json.loads(file.read_text(encoding='utf-8'))
    if record.get('database')=='TransCirc' or 'length_nt_counts' not in record: continue
    records.append({k:v for k,v in record.items() if k in keep})
overlap=[json.loads(file.read_text(encoding='utf-8')) for file in sorted((args.results/'overlap_atlas_flcircas').glob('*.json'))]
for row in overlap:
    offsets=row.get('fl_start_offset_diagnostics',{})
    if offsets.get('0',0)<=0 or offsets['0']<max(offsets.get('-1',0),offsets.get('1',0)):
        raise ValueError('Unvalidated BSJ coordinate convention: '+row.get('species','unknown'))
if not records: raise SystemExit('No matching summaries found')
out=Path(__file__).resolve().parent.parent/'assets'/'data.json'
out.write_text(json.dumps({'records':records,'overlap':overlap},separators=(',',':')),encoding='utf-8')
print(f'Wrote {len(records)} database-species summaries and {len(overlap)} BSJ comparisons to {out}')
