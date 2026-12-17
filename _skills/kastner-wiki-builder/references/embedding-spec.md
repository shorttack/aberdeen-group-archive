# Embedding Spec

## Model
`nomic-embed-text-v2-moe` — 768-dim, MoE variant. Available locally via Ollama once user pulls it. For the build, we use the HuggingFace model `nomic-ai/nomic-embed-text-v1.5` (compatible, same dimension) via `sentence-transformers`.

## Pip install path
```bash
pip install sentence-transformers
```

## Build-time embedding function
```python
from sentence_transformers import SentenceTransformer
model = SentenceTransformer('nomic-ai/nomic-embed-text-v1.5', trust_remote_code=True)

def embed_page(title: str, body_text: str) -> list[float]:
    # Prefix per nomic convention
    text = f"search_document: {title}\n\n{body_text[:2000]}"
    return model.encode(text, normalize_embeddings=True).tolist()
```

## Output: `data/embeddings.parquet`
Columns:
| col | type | example |
|---|---|---|
| page_path | VARCHAR | `entities/ibm.md` |
| page_type | VARCHAR | `entity` |
| slug | VARCHAR | `ibm` |
| title | VARCHAR | `IBM` |
| tier | INTEGER | `1` |
| vector | DOUBLE[] | 768-dim list of floats |

## Query-time (in `scripts/semantic_search.py`)
```python
import duckdb
import numpy as np
from sentence_transformers import SentenceTransformer

con = duckdb.connect('db/kastner.duckdb')
con.execute("INSTALL vss; LOAD vss;")
con.execute("CREATE OR REPLACE TABLE embeddings AS SELECT * FROM 'data/embeddings.parquet';")

model = SentenceTransformer('nomic-ai/nomic-embed-text-v1.5', trust_remote_code=True)

def search(query, k=10):
    qvec = model.encode(f"search_query: {query}", normalize_embeddings=True)
    # Naive cosine via array_cosine_similarity, available in DuckDB >= 1.0
    rows = con.execute("""
        SELECT page_path, title, page_type, tier,
               list_cosine_similarity(vector, ?::DOUBLE[768]) AS score
        FROM embeddings
        ORDER BY score DESC
        LIMIT ?
    """, [qvec.tolist(), k]).fetchall()
    return rows
```

## Local-runtime (Ollama)
The user's `nomic-embed-text-v2-moe` Ollama model can be invoked at query time via Ollama's REST API. The embeddings we ship at build time are interoperable (same model family, same dimension) — but users wanting strict consistency should re-embed at first use:
```bash
ollama embed nomic-embed-text-v2-moe "search_query: ..."
```

## Cost / time budget
- ~8,500 pages × 768-dim = ~26 MB Parquet
- sentence-transformers on CPU: ~10-20 minutes total for 8,500 short texts
- On the build sandbox (no GPU), expect ~15 min
