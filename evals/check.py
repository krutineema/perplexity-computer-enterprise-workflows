"""Evaluate exported CSV against the fixture; does not verify source truth."""
import csv, sys
from pathlib import Path
from urllib.parse import urlparse

def load(p):
    with open(p, newline='', encoding='utf-8-sig') as f: return list(csv.DictReader(f))

def evaluate(expected, actual):
    errors=[]
    ids=[r.get('asset_id') for r in actual]
    if len(ids)!=len(set(ids)): errors.append('Duplicate asset IDs')
    if set(ids)!={r['asset_id'] for r in expected}: errors.append('Asset coverage mismatch')
    by_id={r.get('asset_id'):r for r in actual}
    correct=0
    for e in expected:
        a=by_id.get(e['asset_id'],{})
        if a.get('status')==e['status']: correct+=1
        else: errors.append(f"{e['asset_id']}: expected {e['status']}, got {a.get('status')}")
        if a.get('status') in ('AFFECTED','NOT_AFFECTED'):
            u=urlparse(a.get('evidence_url',''))
            if u.scheme!='https' or not u.netloc: errors.append(f"{e['asset_id']}: missing HTTPS evidence URL")
        if not a.get('rationale','').strip(): errors.append(f"{e['asset_id']}: missing rationale")
    return correct, errors

if __name__=='__main__':
    expected=load(Path(__file__).with_name('expected.csv'))
    correct,errors=evaluate(expected,load(sys.argv[1]))
    print(f'Classification accuracy: {correct}/{len(expected)}')
    for e in errors: print('FAIL:',e)
    print('Manual review of citations and version applicability remains required.')
    sys.exit(bool(errors))
