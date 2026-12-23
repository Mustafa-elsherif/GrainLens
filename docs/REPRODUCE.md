# Rebuild and verify

Use Python 3.12 and Node.js 24. The public demo and the basic command line scorer do not need scientific packages. Retraining and MCP do.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2
python -m unittest discover -s tests -v
node --test
```

Rebuild in a private branch. Training downloads the fixed UCI ZIP to work/, checks its digest and regenerates weights, benchmarks, learning curves, samples and Python reference probabilities. The example CSV is a fixed set of public records. Never substitute private data into the publication workflow.

```sh
python -m grain.train
python -m grain.audit
python -m grain.paired
python -m unittest discover -s tests -v
node --test
```

Random seeds fix the split and initialize learning. Floating-point libraries can change the exact trajectory. Investigate drift in the review counts or scores before updating release notes or assertions. The JavaScript tests replay the complete test split at seven magnifications, checking both accuracy and set coverage for each model.
