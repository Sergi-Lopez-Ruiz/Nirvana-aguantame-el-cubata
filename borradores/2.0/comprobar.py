"""Verifica los inventarios desde la raíz con python borradores/2.0/comprobar.py ../Pustaka"""
import os
from pathlib import Path
import subprocess
import sys
import json

if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    config = json.loads(Path('book.json').read_text(encoding='utf-8'))
    for version in config['editions']:
        subprocess.run([sys.executable, str(Path(sys.argv[1]) / 'tests/test_book.py')],
                       env=dict(os.environ, PUSTAKA_EDITION=version), check=True)
