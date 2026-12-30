# Reproduce the 2026 competition notebook locally (data access required)

The immutable archived notebook at commit `9a70a7cbf928804d2b70dfb8a9ebcff839a5e92f` identifies Kaggle competition source ID **130469**, data bundle version ID **15736488**. The official provider is [March Machine Learning Mania 2026](https://www.kaggle.com/competitions/march-machine-learning-mania-2026/data).

On December 22, 2026, the official unauthenticated competition file-list endpoint responded HTTP **401 Unauthenticated**. No competition CSVs were found in available local archives or saved files. We did not use someone else's account, bypass the rules, or substitute previous-season data. No model run was reproduced. The archived validation outputs remain in the immutable earlier commit, not as fresh metrics in the updated notebook.

An authorized participant who accepts Kaggle's competition data terms may obtain the exact competition files via the site's Data page. Unzip them into `data/march-machine-learning-mania-2026/` (or use an absolute directory), and run:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-local.txt
python -m repro.check_data data/march-machine-learning-mania-2026 --output outputs/data-receipt.json
python -m unittest repro.test_inputs -v
export MARCH_DATA_DIR="$PWD/data/march-machine-learning-mania-2026"
export MARCH_OUTPUT_DIR="$PWD/outputs"
```

Use the notebook in `notebooks/` from an IDE/Jupyter kernel with those environment variables. Missing inputs now fail explicitly rather than returning None. The check validates all 23 expected filenames, basic required column headers, nonempty inputs, every CSV record's field count, record counts and SHA-256 digests. This verifies structure only: it does not certify each field's semantic validity or equivalence to the original Kaggle snapshot. CSVs and outputs are ignored, not committed or redistributed. The original frozen Kaggle requirement list remains in `requirements.txt`; `requirements-local.txt` is a minimal pinned compatible analysis environment, not yet confirmed against the full notebook on real data.

The notebook writes only a local submission CSV; it does not submit a prediction or place a wager. Archived cross-validation/tuning scores are historical evidence, not a new independent holdout or guaranteed forecast. No data were fabricated.
