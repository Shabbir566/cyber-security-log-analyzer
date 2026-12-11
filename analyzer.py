import csv, json
from collections import Counter
from pathlib import Path
BASE = Path(__file__).resolve().parent

def analyze(rows):
    failures = Counter(r['ip'] for r in rows if r['event']=='FAILED')
    return {'events':len(rows),'failed_logins':sum(failures.values()),'alerts':[{'ip':ip,'failures':n,'reason':'Repeated failed logins'} for ip,n in sorted(failures.items()) if n>=3]}

if __name__=='__main__':
    with (BASE/'sample_logs.csv').open() as f: result=analyze(list(csv.DictReader(f)))
    output=json.dumps(result,indent=2)
    (BASE/'results.json').write_text(output+'\n')
    print(output)
