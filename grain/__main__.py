import argparse
import json
from pathlib import Path
from .batch import parse,assess


def main():
    cli=argparse.ArgumentParser(description='Inspect a local measurement batch')
    cli.add_argument('csv',type=Path)
    path=cli.parse_args().csv
    if path.is_symlink() or not path.is_file() or path.stat().st_size>500000:
        cli.error('Use a regular CSV under 500 kB')
    try:
        rows=parse(path.read_text(encoding='utf8'))
        results={k:assess(v) for k,v in rows.items()}
    except (OSError,ValueError) as e:
        cli.error(str(e))
    print(json.dumps(results,allow_nan=False,indent=2))


if __name__=='__main__':
    main()
