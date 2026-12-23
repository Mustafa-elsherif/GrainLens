# Read-only specimen tools

Install requirements.txt in a virtual environment and set the absolute paths in your local MCP client.

```json
{"mcpServers":{"grainlens":{"command":"/opt/GrainLens/.venv/bin/python","args":["/opt/GrainLens/server.py"]}}}
```

| Tool | Example arguments | Result |
|---|---|---|
| inspect_bean | {"sample_id":6604,"scale":1.2} | Scores and candidate sets for both networks |
| scale_sweep | {"sample_id":6604} | Top varieties at seven scale factors |
| similar_shapes | {"sample_id":6604,"limit":4} | Nearby public specimens by shape |

Retrieval ranks standardized Euclidean distances among the public test specimens and excludes the current row. Centering cancels in pairwise differences. The ranking never uses the labels. It is intended for comparison, not independent validation. Identifiers correspond to source rows, not customer records. No tool reads an arbitrary path or sends a network request.
