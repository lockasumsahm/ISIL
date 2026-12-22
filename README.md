# ISIL

ISIL (Internet Safety Intelligence Layer) contains a FastAPI prototype and the architecture for a website security guardian. The [MVP specification](mvp/ISIL-MVP-001.md) and [connection flow](mvp/ISIL-CONNECTION-UX-001.md) describe the planned product. The [master index](ISIL-MASTER-INDEX-001/ISIL-MASTER-INDEX-001.md) links to the governing architecture.

## Run the prototype

From the repository root with Python 3.12:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

- `GET /` confirms that the application is running.
- `GET /health` reports the application version and configured adapter modes. It does not contact providers or check database readiness.
- `GET /docs` lists the registered FastAPI routes.

With no provider keys, health lists the mock adapters by default. Set `USE_MOCK_ADAPTERS_WHEN_NO_KEYS=false` to disable that fallback. Provider keys can be supplied as environment variables. Keep credentials out of version control.

To run in Docker:

```bash
docker build -t isil .
docker run --rm -p 127.0.0.1:8000:8000 isil
```

## Implementation status

The repository includes adapter code, signal fusion, database models, and feedback helpers. The prototype exposes liveness and API documentation. The end-to-end content safety pipeline, dashboard, admin API and website assessment workflow are still unavailable in this checkout. The repository does not ship deployed fusion weights or jurisdiction thresholds.

## Tests

```bash
python -m pytest
```

Fusion tests use synthetic weights and thresholds in temporary files. These check the scoring and threshold behavior without defining deployment policy. The health test exercises the registered application and checks that disabling mocks leaves the adapter list empty when no providers are configured.

See [AGENTS.md](AGENTS.md) for the engineering and validation rules.

Proprietary — ISIL © 2026. All rights reserved.
