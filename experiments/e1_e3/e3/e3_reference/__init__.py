"""E3 provenance experiment. Mathematics is supplied by unchanged E1/E2."""
from pathlib import Path
import sys
for name in ('e1','e2'):
    path=Path(__file__).resolve().parents[2]/name
    if not path.is_dir():raise ImportError('Keep experiments/e1, e2 and e3 together')
    if str(path) not in sys.path:sys.path.insert(0,str(path))
__version__='1.0.0'
