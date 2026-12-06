#!/bin/bash
set -e

cat >> /app/app.py <<'PY'

@app.get("/products/search")
def search_products(q: str):
    return [
        p for p in products
        if q.lower() in p["name"].lower()
    ]
PY