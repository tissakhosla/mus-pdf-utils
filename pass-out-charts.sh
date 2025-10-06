#!/usr/bin/env bash
# Usage: ./copy_pdfs.sh "<prefix>" /path/to/source /path/to/target
# Example: ./copy_pdfs.sh "Caravan V1" /home/ubuntu/pdfs /home/ubuntu/Caravan

set -euo pipefail

# check arguments
if [ "$#" -ne 3 ]; then
  echo "Usage: $0 <prefix> <source_dir_with_pdfs> <target_dir_with_subdirs>"
  exit 1
fi

prefix="$1"  # e.g. "Caravan V1"
src="$2"     # where PDFs live
dst="$3"     # where directories live

# ensure directories exist
if [ ! -d "$src" ]; then
  echo "Source directory not found: $src" >&2
  exit 1
fi
if [ ! -d "$dst" ]; then
  echo "Target directory not found: $dst" >&2
  exit 1
fi

# loop through each subdirectory in the target dir
for d in "$dst"*/; do
  dir=$(basename "$d")
  pdf="$src$prefix - $dir.pdf"
  if [ -f "$pdf" ]; then
    cp -v "$pdf" "$d"
  else
    echo "No matching PDF for $dir"
  fi
done
