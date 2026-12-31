"""Verifica el selector de Pustaka sin generar ninguna edición.
Desde la raíz del libro, python borradores/2.0/comprobar.py ../Pustaka
"""
from pathlib import Path
import sys
import importlib.util

def main():
    root = Path(__file__).resolve().parents[2]
    if Path.cwd() != root or len(sys.argv) != 2:
        raise SystemExit(__doc__)
    source = Path(sys.argv[1]).resolve() / 'project.py'
    spec = importlib.util.spec_from_file_location('selector', source)
    selector = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(selector)
    for lang in selector.LANGS:
        files = selector.discover(lang)
        for path in files.values():
            if path.resolve().parent != root / 'docs' / lang:
                raise SystemExit(f'Archivo fuera de la edición vigente: {path}')
        print(f'{lang} · {len(files)} textos seleccionados de docs/{lang}/')
    if not selector.discover('es'):
        raise SystemExit('Falta el manuscrito español de la edición vigente.')

if __name__ == '__main__':
    main()
