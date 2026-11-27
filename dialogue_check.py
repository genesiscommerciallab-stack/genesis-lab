import json, sys

def validate(g):
 odes, start = g['nodes'], g['start']
    if not isinstance(start,str) or not isinstance( odes,dict) or not all(isinstance(v,list) and all(isinstance(t,str) for t in v) for v in odes.values()):
        raise ValueError('Expected start ID and nodes mapping IDs to target lists')
 seen=set(); pending=[start] if start in odes else []
    while pending:
 =pending.pop()
        if in seen: continue
 seen.add( ); pending.extend(t for t in odes[ ] if t in odes)
    return dict(invalid_start=start not in odes, broken_links=sorted([ ,t] for ,v in odes.items() for t in v if t not in odes), unreachable=sorted(set( odes)-seen), reachable_endings=sorted( for in seen if not odes[ ]))

def main():
    try:
        with open(sys.argv[1],encoding='utf-8') as f: r=validate(json.load(f))
        print(json.dumps(r,indent=2))
        return int(bool(r['invalid_start'] or r['broken_links'] or r['unreachable'] or not r['reachable_endings']))
    except (OSError,ValueError,KeyError,TypeError,IndexError) as e:
        print(str(e),file=sys.stderr); return 2
if __name__=='__main__': sys.exit(main())
