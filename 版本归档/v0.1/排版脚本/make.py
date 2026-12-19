from pathlib import Path
import sys
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[2] / '游戏设计' / '数值推演'))
for src in ('book.py','pages.py','sheets.py'):
    exec(compile((here / src).read_text(encoding='utf-8'),src,'exec'))
