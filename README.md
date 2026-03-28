# ndjson-tool
Process NDJSON/JSONL files: filter, pluck, count, stats. Zero dependencies.
## Usage
```
cat logs.jsonl | python3 ndjson_tool.py filter level=error
cat data.jsonl | python3 ndjson_tool.py pluck name
python3 ndjson_tool.py stats data.jsonl
```
