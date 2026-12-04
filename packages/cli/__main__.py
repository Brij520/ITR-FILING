import argparse, json, sys
from packages.tax_engine.engine import calculate, Unsupported

def main():
    p = argparse.ArgumentParser(prog='taxsetu', description='Local, narrow-scope tax estimate (not a return).')
    p.add_argument('input', help='Path to internal JSON input')
    args = p.parse_args()
    try:
        with open(args.input, encoding='utf-8') as f: data = json.load(f)
        print(json.dumps(calculate(data), indent=2))
    except (OSError, ValueError, Unsupported) as e:
        print('Error: ' + str(e), file=sys.stderr); return 2
    return 0
if __name__ == '__main__': sys.exit(main())
