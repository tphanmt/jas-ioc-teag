"""Historical evidence adapters to accepted E1–E4, no numerical threat engine."""
import sys
from pathlib import Path
for name in ('e1','e2','e3','e4'):
 p=str(Path(__file__).resolve().parents[2]/name)
 if p not in sys.path:sys.path.insert(0,p)
__version__='1.0.1'
