# Aggregate arithmetic only: no corpus, real transport, model or network access.
import csv,json,pathlib
P=pathlib.Path(__file__).resolve().parent
with (P/'status_token_counts.csv').open(newline='',encoding='utf-8') as f: rows=list(csv.DictReader(f))
j=json.loads((P/'other_aggregates.json').read_text(encoding='utf-8'))
r={int(x['n']):100*(1-int(x['index_tokens'])/int(x['direct_tokens'])) for x in rows}
assert all(abs(r[int(x['n'])]-float(x['relative_reduction_pct']))<1e-8 for x in rows)
w=j['wire_transport'];s=j['synthetic_transport'];t=j['reader_timing']
out={'token_reduction_pct':r,'wire_reduction_pct':100*(1-w['wire_bytes']/w['raw_bytes']),'synthetic_wire_reduction_pct':100*(1-s['wire']/s['raw']),'reader_time_reduction_pct':100*(1-t['index_s']/t['direct_s']),'synthetic_paired_diff_ms':s['paired_diff_ms']}
assert abs(out['wire_reduction_pct']-w['reduction_pct'])<1e-8 and abs(out['synthetic_wire_reduction_pct']-s['saving_pct'])<1e-8 and abs(out['reader_time_reduction_pct']-t['relative_reduction_pct'])<1e-8
print(json.dumps(out,sort_keys=True))
