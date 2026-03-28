#!/usr/bin/env python3
"""ndjson_tool - Process NDJSON/JSONL files (filter, map, count, stats)."""
import sys, json, re

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage:\n  ndjson_tool.py count [FILE]\n  ndjson_tool.py filter KEY=VAL [FILE]\n  ndjson_tool.py pluck KEY [FILE]\n  ndjson_tool.py head N [FILE]\n  ndjson_tool.py pretty [FILE]"); return
    cmd = args[0]
    src = open(args[-1]) if len(args)>1 and not args[-1].startswith('-') and '=' not in args[-1] and not args[-1].isdigit() else sys.stdin
    
    if cmd == 'count':
        print(sum(1 for _ in src))
    elif cmd == 'head':
        n = int(args[1]) if len(args)>1 and args[1].isdigit() else 10
        for i, line in enumerate(src):
            if i >= n: break
            print(json.dumps(json.loads(line), indent=2))
    elif cmd == 'pretty':
        for line in src:
            print(json.dumps(json.loads(line), indent=2))
    elif cmd == 'filter':
        k, v = args[1].split('=', 1)
        for line in src:
            obj = json.loads(line)
            if str(obj.get(k, '')) == v:
                print(line, end='')
    elif cmd == 'pluck':
        key = args[1]
        for line in src:
            obj = json.loads(line)
            val = obj.get(key)
            if val is not None: print(val)
    elif cmd == 'stats':
        counts, total = {}, 0
        for line in src:
            obj = json.loads(line)
            total += 1
            for k in obj: counts[k] = counts.get(k, 0) + 1
        print(f"Records: {total}")
        for k, c in sorted(counts.items(), key=lambda x:-x[1]):
            print(f"  {k}: {c} ({c/total*100:.0f}%)")

if __name__ == '__main__': main()
