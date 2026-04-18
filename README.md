# smoketest-st12

Minimal Python project used to validate the Valaris Alpha auto-merge loop end-to-end.

Two independent modules will be added by agents:
- `src/greet.py` — `greet(name: str) -> str`
- `src/farewell.py` — `farewell(name: str) -> str`

Tests live in `tests/`.

## Run

```bash
pip install -e .
pytest
```
