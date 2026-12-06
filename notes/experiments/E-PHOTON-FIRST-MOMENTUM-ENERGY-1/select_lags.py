"""Keep every original block and diagnostic, with correlators through lag four."""
import argparse
import csv
import hashlib
from pathlib import Path


def write_blocks(source, target):
    target.mkdir(parents=True, exist_ok=True)
    manifest = []
    for path in sorted(source.glob("L*-T*-*.tsv")):
        with path.open() as original, (target / path.name).open("w") as output:
            reader = csv.DictReader(original, delimiter="\t")
            names = [name for name in reader.fieldnames
                     if not (name[0] in "CXB" and name[1:].isdigit() and int(name[1:]) > 4)]
            writer = csv.DictWriter(output, fieldnames=names, delimiter="\t",
                                    lineterminator="\n", extrasaction="ignore")
            writer.writeheader()
            block = -1
            for block, row in enumerate(reader):
                if int(row["block"]) != block:
                    raise ValueError(f"Unexpected block sequence in {path.name}")
                writer.writerow(row)
            if block != 63:
                raise ValueError(f"Expected 64 blocks in {path.name}")
        manifest.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}")
    if not manifest:
        raise ValueError("No completed sample files in the source directory")
    (target / "full-streams.sha256").write_text("\n".join(manifest) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("target", type=Path)
    args = p.parse_args()
    if args.source.resolve() == args.target.resolve():
        p.error("choose a separate output directory")
    write_blocks(args.source, args.target)
