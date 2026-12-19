"""E2 reference package; imports its unchanged sibling E1 foundation."""
from pathlib import Path
import sys
_E1 = Path(__file__).resolve().parents[2] / 'e1'
if not (_E1 / 'e1_reference').is_dir():
    raise ImportError('Place experiments/e1 beside experiments/e2; see README')
if str(_E1) not in sys.path:
    sys.path.insert(0, str(_E1))
__version__ = '1.0.1'
