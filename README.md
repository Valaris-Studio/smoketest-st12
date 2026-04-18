# smoketest-st12

Minimal Python project used to validate the Valaris Alpha auto-merge loop end-to-end.

Modules added by agents:
- `src/greet.py` — `greet(name: str) -> str` — returns `"Hello, <name>!"`
- `src/farewell.py` — `farewell(name: str) -> str` — returns `"Goodbye, <name>."`
- `src/welcome.py` — `welcome(name: str) -> str` — returns `"Welcome, <name>!"`

Tests live in `tests/`.

## Run

```bash
pip install -e .
pytest
```
