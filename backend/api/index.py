import sys
import types
from pathlib import Path

backend_root = Path(__file__).resolve().parents[1]

backend_package = types.ModuleType("backend")
backend_package.__path__ = [str(backend_root)]
backend_package.__package__ = "backend"

sys.modules.setdefault("backend", backend_package)

from src.api.main import app