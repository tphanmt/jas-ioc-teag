"""Separate-process exact-rational audit. Imports no primary evaluator modules.
Run after e1_reference.run. Reconstructs the field and event from independent
integer truth tables, and compares every exported field row and model bound.
"""
import csv
import json
import sys
from fractions import Fraction
from pathlib import Path
from oracle import FLAT, LABEL, B_ONLY, SCENARIOS, reference


def verify(directory):
    directory = Path(directory)
    tolerance = Fraction(1,10**12)
    discrepancies = []
    max_error = Fraction(0)
    checked_fields = 0
    for row in json.loads((directory/'fields.json').read_text()):
        h = row['hypothesis']
        variables = ('O_A','O_B','C_A','C_B','I')
        bits = tuple(int(h[k]) for k in variables)
        number = int(''.join(str(v) for v in bits),2)
        assignment = ({0:0,1:1,2:0,3:1,4:1} if row['witness_fixture'] == 'K6' else SCENARIOS[row['scenario']])
        raw = Fraction(str(row['q'])) if any(bits[i] != v for i,v in assignment.items()) else Fraction(1)
        expected_events = {'flat':number in FLAT,'pathway_label':number in LABEL}
        if row['witness_fixture'] in ('K2','K3','K4','K6'):
            expected_events['full_joint'] = number in B_ONLY
        elif row['witness_fixture'] == 'K5':
            expected_events['full_joint'] = number in B_ONLY or (h['interface_A'] and number in (21,23,29,31))
        else:
            expected_events['full_joint'] = number in LABEL
        if Fraction(str(row['raw'])) != raw or Fraction(str(row['normalized'])) != raw or row['event_membership'] != expected_events:
            discrepancies.append({'field_row':checked_fields})
        checked_fields += 1
    rows = []
    results = json.loads((directory/'results.json').read_text())
    for row in results:
        values = reference(row['scenario'],row['model'],str(row['q']),row['witness_fixture'])
        actual = tuple(row[k] for k in ('possibility','necessity','width'))
        errors = [abs(Fraction(str(a))-e) for a,e in zip(actual,values)]
        errors += [abs(Fraction(str(row['choquet_lower']))-values[1]),abs(Fraction(str(row['choquet_upper']))-values[0])]
        max_error = max(max_error,*errors)
        if max(errors) > tolerance or row['raw_peak'] != 1:
            discrepancies.append({'scenario':row['scenario'],'model':row['model']})
        rows.append({'scenario':row['scenario'],'witness_fixture':row['witness_fixture'],'q':row['q'],
          'model':row['model'],'possibility_exact':str(values[0]),'necessity_exact':str(values[1]),'width_exact':str(values[2])})
    with (directory/'independent_reference.csv').open('w',newline='') as stream:
        writer = csv.DictWriter(stream,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    report = {'method':'Separate process; integer truth tables; fractions.Fraction; no production imports',
      'comparison_count':len(rows),'field_rows_checked':checked_fields,
      'maximum_absolute_error':float(max_error),'tolerance':float(tolerance),'discrepancies':discrepancies,
      'status':'passed' if not discrepancies else 'failed'}
    (directory/'independent_verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    return not discrepancies

if __name__ == '__main__':
    raise SystemExit(0 if verify(sys.argv[1] if len(sys.argv)>1 else 'results') else 1)
