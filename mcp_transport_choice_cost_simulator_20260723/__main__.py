import argparse,json,csv,pathlib,statistics
def load(path):
    rows=list(csv.DictReader(open(path,encoding='utf-8'))); return rows
def simulate(rows, calls, tokens_per_kb=260):
    out=[]
    for r in rows:
        kb=float(r['overhead_kb']); latency=float(r['latency_ms']); fail=float(r.get('failure_rate',0))
        tokens=round(kb*tokens_per_kb*calls); p95=round(latency*(1+fail)*calls/1000,2)
        out.append({'transport':r['transport'],'daily_calls':calls,'overhead_tokens':tokens,'latency_seconds':p95,'score':round(tokens/1000+p95,2)})
    return sorted(out,key=lambda x:x['score'])
def main(argv=None):
    ap=argparse.ArgumentParser(description='Compare MCP stdio/http/sse transport overhead for agent workloads.'); ap.add_argument('csv'); ap.add_argument('--calls',type=int,default=1000); ns=ap.parse_args(argv)
    print(json.dumps({'best':simulate(load(ns.csv),ns.calls)[0],'options':simulate(load(ns.csv),ns.calls)},indent=2))
if __name__=='__main__': main()
