# mus-lib-utils

Utilities for prepping and distributing PDF charts for the band. The `pdf` package wraps a couple of small helpers built on top of [pypdf](https://pypdf.readthedocs.io/) and the root directory also contains a shell script for copying charts into individual folders.

## Requirements

- Python 3.9+
- `pip` for installing dependencies
- [`pypdf`](https://pypdf.readthedocs.io/) (install manually; there is no `requirements.txt` yet)

## Setup

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install pypdf
```

Activate the virtual environment whenever you want to use the utilities.

## Usage

### Merge PDF parts

Combine selected PDF parts into a single score:

```bash
python -m pdf.merge Alto.pdf Tenor.pdf Bari.pdf Full-Score.pdf
```

Merge every PDF in a directory (sorted by instrument name, using the `SCORE_ORDER` list in `pdf/merge.py`) into a new file:

```bash
python -m pdf.merge -a charts/ Caravan-V1.pdf
```

You will see each file listed as it is appended, followed by a summary once the merged file is written.

### Delete pages from a PDF

Create a trimmed copy of a PDF, excluding specific pages (page numbers are 1-based):

```bash
python -m pdf.delete Caravan-V1.pdf 1 2 5
```

The script writes the result next to the original file, inserting `_trimmed` (or `_trimmed(n)` if a file with that name already exists) before the extension.

### Pass out charts to directories

The root-level helper `pass-out-charts.sh` copies charts into folders that match the directory names. Example:

```bash
./pass-out-charts.sh "Caravan V1" /path/to/source/ /path/to/target/
```

This looks for files named like `Caravan V1 - Trumpet.pdf` in the source directory and copies them into subdirectories under the target folder that share the part name. Run `chmod +x pass-out-charts.sh` once to make it executable if needed.

## Notes

- The utilities expect to be run from the project root so that Python can locate the `pdf` package.
- You can also import the functions (`pdf.merge.merge` and `pdf.delete.delete`) into other scripts if you prefer to use them programmatically.
- Consider adding a `requirements.txt` if you plan to share or deploy this bundle.
