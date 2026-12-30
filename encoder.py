"""Encode one file as Base64 without changing the original."""

import argparse
import base64
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    source = parser.parse_args().file
    target = source.with_name(source.name + ".b64")
    try:
        encoded = base64.b64encode(source.read_bytes())
        with target.open("xb") as output:
            output.write(encoded)
    except OSError as error:
        parser.error(str(error))
    print(target)


if __name__ == "__main__":
    main()
