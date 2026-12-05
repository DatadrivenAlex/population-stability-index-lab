import bisect, math

def run(data):
    bounds=data['boundaries']; base=data['baseline']; current=data['current']; smooth=data.get('smoothing',0.5)
    def number(x): return not isinstance(x,bool) and isinstance(x,(int,float)) and math.isfinite(x)
    if not isinstance(bounds,list) or any(not number(x) for x in bounds) or any(a>=b for a,b in zip(bounds,bounds[1:])):
        raise ValueError('boundaries must be finite and strictly increasing')
    if not number(smooth) or smooth<=0: raise ValueError('smoothing must be positive and finite')
    if not isinstance(base,list) or not isinstance(current,list) or not base or not current or any(not number(x) for x in base+current):
        raise ValueError('samples must be nonempty finite numeric lists')
    bc=[0]*(len(bounds)+1); cc=[0]*len(bc)
    for x in base: bc[bisect.bisect_right(bounds,x)]+=1
    for x in current: cc[bisect.bisect_right(bounds,x)]+=1
    rows=[]
    for i,(a,b) in enumerate(zip(bc,cc)):
        p=(a+smooth)/(len(base)+smooth*len(bc)); q=(b+smooth)/(len(current)+smooth*len(bc))
        rows.append({'index':i,'lower_inclusive':bounds[i-1] if i else None,'upper_exclusive':bounds[i] if i<len(bounds) else None,'baseline_count':a,'current_count':b,'baseline_share':p,'current_share':q,'contribution':(q-p)*math.log(q/p)})
    return {'psi':sum(r['contribution'] for r in rows),'bins':rows,'smoothing':smooth}


if __name__ == '__main__':
    import argparse, json
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', help='Path to input JSON')
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding='utf-8'))
    print(json.dumps(run(data), ensure_ascii=False, indent=2, allow_nan=False))
