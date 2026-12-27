# Aggregate arithmetic only: no inference, original-data loading or network access.
import csv, json, pathlib
P=pathlib.Path(__file__).resolve().parent
def read(n):
    with (P/n).open(newline='',encoding='utf-8') as f:return list(csv.DictReader(f))
long=read('long.csv');mixed={r['profile']:r for r in read('mixed.csv')};peak=read('peak.csv')[0]
a=mixed['stock8'];b=mixed['candidate16']
out={'scoped_exact':sum(int(r['exact']) for r in long),'checks':sum(int(r['checks']) for r in long),'mixed_request_delta_pct':100*(float(a['request_wall_s'])/float(b['request_wall_s'])-1),'mixed_task_labelled_interval_delta_pct':100*(float(a['task_wall_s'])/float(b['task_wall_s'])-1),'peak_output_e2e':int(peak['output_tokens'])/float(peak['request_wall_s']),'width_cases':len(read('width.csv'))}
assert out['scoped_exact']==out['checks']==123
assert abs(out['mixed_request_delta_pct']-(-0.2308))<.0001
assert abs(out['mixed_task_labelled_interval_delta_pct']-(-0.2434))<.0001
assert abs(out['peak_output_e2e']-304.859)<.001
print(json.dumps(out,sort_keys=True))
