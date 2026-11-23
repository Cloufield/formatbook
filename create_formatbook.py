import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description="Build formatbook.json from formats/*.json.")
    parser.add_argument("--order-from", type=Path, help="Use this formatbook's order for existing entries.")
    args = parser.parse_args()

    output = ROOT / "formatbook.json"
    order_path = args.order_from or output
    previous_order = {}
    if args.order_from is not None or output.exists():
        previous_order = json.loads(order_path.read_text(encoding="utf-8"))
    formats = {path.stem: path for path in sorted((ROOT / "formats").glob("*.json"))}
    names = [name for name in previous_order if name in formats]
    names.extend(name for name in formats if name not in previous_order)
    book = {name: json.loads(formats[name].read_text(encoding="utf-8")) for name in names}
    output.write_text(json.dumps(book, indent=4), encoding="utf-8")


if __name__ == "__main__":
    main()
