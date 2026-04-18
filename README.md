# smoketest-st12

Minimal Python project used to validate the Valaris Alpha auto-merge loop end-to-end.

Modules added by agents:
- `src/greet.py` — `greet(name: str) -> str` → `"Hello, <name>!"`
- `src/farewell.py` — `farewell(name: str) -> str` → `"Goodbye, <name>."`
- `src/welcome.py` — `welcome(name: str) -> str` → `"Welcome, <name>!"`
- `src/thanks.py` — `thanks(name: str) -> str` → `"Thanks, <name>!"`

Tests live in `tests/`.

## Run

```bash
pip install -e .
pytest
```
