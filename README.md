# TAS-B GitHub Package

GitHub-safe packaging of the retrieval model `sentence-transformers/msmarco-distilbert-base-tas-b`.

## What Is Included

- Small model/config/tokenizer files copied directly into `model/`
- Large weight files split into shards smaller than GitHub's per-file limit
- `reconstruct_model.py` to rebuild the original model directory after cloning
- Build metadata in `manifest.json`

## Directory Layout

```text
model/
  config.json
  ...
  model.safetensors.part-00000
  model.safetensors.part-00001
  ...
reconstruct_model.py
manifest.json
```

## Package Summary

- Source repo id: `sentence-transformers/msmarco-distilbert-base-tas-b`
- Original file count: 12
- Large files sharded: 1
- Max shard bytes: 62914560

## Reconstruct After Cloning

```bash
python3 reconstruct_model.py --src-dir model --out-dir msmarco-distilbert-base-tas-b
```

After reconstruction, point your loader to the generated `msmarco-distilbert-base-tas-b/` directory.
