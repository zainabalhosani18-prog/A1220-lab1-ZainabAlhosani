"""Command-line entry point for the receipt extraction application.

This module provides the CLI and orchestrates the end-to-end flow:
1) list receipt image files in a directory,
2) encode each image in base64,
3) call the language model to extract receipt fields,
4) produce a JSON dictionary mapping filenames to extracted fields.
"""

import argparse
import json

from . import file_io as io_mod
from . import gpt

def sanitize_amount(value):
    """Sanitize the extracted amount by removing '$' and converting to float.

    Args:
        value: The amount value returned by the language model.

    Returns:
        The sanitized amount as a float if possible; otherwise the original value.
    """
    if isinstance(value, str):
        value = value.replace("$", "").strip()
        try:
            return float(value)
        except ValueError:
            return value
    if isinstance(value, (int, float)):
        return float(value)
    return value



def process_directory(dirpath: str) -> dict:
    """Process all receipt image files in a directory.

    For every file found in `dirpath`, this function:
    - reads and base64-encodes the file contents,
    - sends the image to the language model,
    - stores the extracted fields keyed by the original filename.

    Args:
        dirpath: Path to a directory containing receipt image files.

    Returns:
        A dictionary mapping each filename (str) to the extracted receipt data
        (dict) returned by the language model.
    """
    results = {}
    for name, path in io_mod.list_files(dirpath):
        image_b64 = io_mod.encode_file(path)
        data = gpt.extract_receipt_info(image_b64)
        data["amount"] = sanitize_amount(data.get("amount"))
        results[name] = data
    return results


def main() -> None:
    """Parse CLI arguments and run the receipt extraction pipeline.

    The program expects a single positional argument: the directory path
    containing receipt images. When `--print` is provided, the resulting JSON
    is printed to stdout.

    Returns:
        None
    """
    parser = argparse.ArgumentParser(
        description="Extract structured information from receipt images."
    )
    parser.add_argument(
        "dirpath",
        help="Path to a directory containing receipt image files.",
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="Print the extracted JSON to stdout.",
    )
    args = parser.parse_args()

    data = process_directory(args.dirpath)
    if args.print:
        print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
