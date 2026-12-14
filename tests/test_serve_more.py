"""More serve tests."""
import importlib.util
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "http_server", Path(__file__).resolve().parents[1] / "examples" / "http_server.py"
)
serve = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(serve)


def test_serve_module():
    assert hasattr(serve, 'serve')
