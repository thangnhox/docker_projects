#!/usr/bin/env python3
import argparse
import json
import sys
import pandas as pd


def json_to_excel(input_path, output_path):
    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        data = [data]
    df = pd.json_normalize(data)
    df.to_excel(output_path, index=False)


def excel_to_json(input_path, output_path):
    df = pd.read_excel(input_path)
    records = json.loads(df.to_json(orient="records"))
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser(
        description="Convert between JSON and Excel (.xlsx) files."
    )
    parser.add_argument("input", help="Input file (.json or .xlsx)")
    parser.add_argument("output", help="Output file (.xlsx or .json)")
    args = parser.parse_args()

    in_ext = args.input.rsplit(".", 1)[-1].lower()
    out_ext = args.output.rsplit(".", 1)[-1].lower()

    if in_ext == "json" and out_ext == "xlsx":
        json_to_excel(args.input, args.output)
    elif in_ext in ("xlsx", "xls") and out_ext == "json":
        excel_to_json(args.input, args.output)
    else:
        sys.exit(f"Unsupported conversion: {in_ext} -> {out_ext}")

    print(f"Converted {args.input} -> {args.output}")


if __name__ == "__main__":
    main()
