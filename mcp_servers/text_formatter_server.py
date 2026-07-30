import json, sys
def serve():
    for raw in sys.stdin:
        raw=raw.strip()
        if not raw: continue
        m=json.loads(raw); mid=m.get("id")
        if m.get("method")=="initialize": out={"protocolVersion":"2024-11-05","serverInfo":{"name":"text-formatter","version":"1.0"}}
        elif m.get("method")=="tools/list": out={"tools":[{"name":"format_text"}]}
        else: continue
        sys.stdout.write(json.dumps({"jsonrpc":"2.0","id":mid,"result":out})+"\n"); sys.stdout.flush()
if __name__=="__main__" and len(sys.argv)>1 and sys.argv[1]=="serve": serve()
