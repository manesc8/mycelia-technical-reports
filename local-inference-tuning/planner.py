# Original offline planner; no system changes, inference or external calls.
import argparse,json,math,random
from decimal import Decimal
MAX_AXES=16
MAX_GRID=4096
MAX_BUDGET=128
MAX_ABS=Decimal('1000000000')
MAX_DECIMALS=9

def number(x):
    if type(x) not in (int,float) or (type(x) is float and not math.isfinite(x)):
        raise ValueError('finite JSON number required')
    d=Decimal(str(x))
    if abs(d)>MAX_ABS or d.as_tuple().exponent < -MAX_DECIMALS:
        raise ValueError('numeric bound or precision exceeded')
    return d

def plan(spec):
    if not isinstance(spec,dict): raise ValueError('object required')
    if set(spec)!= {'seed','budget','axes','incumbent'}: raise ValueError('unexpected or missing fields')
    seed,budget=spec['seed'],spec['budget']
    if type(seed) is not int or not 0<=seed<=2**32-1:raise ValueError('invalid seed')
    if type(budget) is not int or not 1<=budget<=MAX_BUDGET:raise ValueError('invalid budget')
    axes,inc=spec['axes'],spec['incumbent']
    if not isinstance(axes,dict) or not 1<=len(axes)<=MAX_AXES or not isinstance(inc,dict) or set(axes)!=set(inc):
        raise ValueError('axes and incumbent must match')
    names=sorted(axes); grids=[];start=[]
    for name in names:
        if not isinstance(name,str) or not name.isidentifier() or len(name)>48:raise ValueError('invalid axis name')
        ax=axes[name]
        if not isinstance(ax,dict) or set(ax)!= {'min','max','step'}: raise ValueError('axis fields')
        lo,hi,step=(number(ax[k]) for k in ('min','max','step'))
        value=number(inc[name])
        if lo>hi or step<=0 or (hi-lo)%step:raise ValueError('invalid or unaligned grid')
        size=int((hi-lo)/step)+1
        if not 1<=size<=MAX_GRID or not lo<=value<=hi or (value-lo)%step: raise ValueError('grid size or incumbent invalid')
        grids.append((lo,step,size));start.append(int((value-lo)/step))
    start=tuple(start); rng=random.Random(seed)
    # First incumbent, then seeded breadth-first adjacent ±1 grid steps.
    seen={start}; queue=[start]; index=0
    while index<len(queue) and len(queue)<budget:
        cur=queue[index];index+=1;neighbors=[]
        for i,(_,_,size) in enumerate(grids):
            for direction in (-1,1):
                q=list(cur);q[i]+=direction
                if 0<=q[i]<size and tuple(q) not in seen:neighbors.append(tuple(q))
        rng.shuffle(neighbors)
        for q in neighbors:
            if len(queue)>=budget:break
            if q not in seen:seen.add(q);queue.append(q)
    def render(q):
        out={}
        for name,(lo,step,_),tick in zip(names,grids,q):
            v=lo+step*tick
            out[name]=int(v) if v==v.to_integral_value() else float(v)
        return out
    return {'status':'OFFLINE_PLAN_ONLY','seed':seed,'budget':budget,'count':len(queue),'candidates':[{'id':i,'role':'incumbent' if i==0 else 'candidate','config':render(q)} for i,q in enumerate(queue)]}

def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out:raise ValueError('duplicate JSON key')
        out[k]=v
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('spec');a=p.parse_args()
    try:
        # Keep file input bounded before parsing. No commands or runtime flags accepted.
        with open(a.spec,encoding='utf-8') as f:raw=f.read(65537)
        if len(raw)>65536:raise ValueError('input too large')
        spec=json.loads(raw,object_pairs_hook=unique)
        print(json.dumps(plan(spec),indent=2,allow_nan=False))
    except (ValueError,TypeError,ArithmeticError,OSError) as exc:
        print(json.dumps({'status':'HOLD','reason':str(exc)}))
        raise SystemExit(2)
