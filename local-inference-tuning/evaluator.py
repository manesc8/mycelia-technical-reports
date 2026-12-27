# Original offline advisory code; no hardware, process, network or filesystem mutation.
import argparse,json,math,sys

def evaluate(r, threshold=0.05):
    if not isinstance(r,dict): return {'decision':'HOLD','reason':'invalid receipt'}
    if type(threshold) not in (int,float) or (type(threshold) is float and not math.isfinite(threshold)) or threshold<0: return {'decision':'HOLD','reason':'invalid threshold'}
    if r.get('candidate_correct') is False: return {'decision':'REJECT','reason':'correctness regression'}
    required=('fresh_telemetry','same_conditions','rollback_verified','candidate_correct','full_workflow_boundary','holdout')
    missing=[k for k in required if r.get(k) is not True]
    if missing: return {'decision':'HOLD','reason':'missing required evidence','fields':missing}
    vals=[r.get(k) for k in ('stock_successes','candidate_successes','stock_workflow_s','candidate_workflow_s')]
    if any(type(x) not in (int,float) or (type(x) is float and not math.isfinite(x)) or x<=0 for x in vals): return {'decision':'HOLD','reason':'invalid measurement'}
    a,b,t,u=vals
    if type(a) is not int or type(b) is not int: return {'decision':'HOLD','reason':'success counts must be integers'}
    if b<a: return {'decision':'REJECT','reason':'fewer verified successful tasks'}
    try:
        stock=3600*a/t; candidate=3600*b/u; gain=candidate/stock-1
    except (OverflowError,ZeroDivisionError):
        return {'decision':'HOLD','reason':'nonfinite computed goodput'}
    if not all(math.isfinite(x) for x in (stock,candidate,gain)) or stock<=0 or candidate<=0:
        return {'decision':'HOLD','reason':'nonfinite computed goodput'}
    return {'decision':'GO_TO_REVIEW' if gain>=threshold else 'HOLD','gain':gain,'stock_goodput':stock,'candidate_goodput':candidate,'reason':'advisory only; no runtime authority'}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('receipt');p.add_argument('--threshold',type=float,default=.05);a=p.parse_args()
    with open(a.receipt,encoding='utf-8') as f: r=json.load(f)
    print(json.dumps(evaluate(r,a.threshold),indent=2,allow_nan=False))
