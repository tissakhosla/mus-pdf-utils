import sys
import glob
import os
from pypdf import PdfWriter

SCORE_ORDER = [
    "Trumpet",
    "Alto",
    "Tenor",
    "Baritone",
    "Trombone",
    "Guitar",
    "Piano",
    "Bass",
    "Drums"
]

def get_score_order(filename):
    name = filename.lower()
    for i, instrument in enumerate(SCORE_ORDER):
        if instrument.lower() in name:
            return i
    return len(SCORE_ORDER)

def merge_pdfs(pdf_files, output_path):
    merger = PdfWriter()
    for pdf in pdf_files:
        print(f"Adding {pdf}")
        merger.append(pdf)
    merger.write(output_path)
    merger.close()
    print(f"Merged {len(pdf_files)} PDFs into {output_path}")

def merge_main():
    args = sys.argv[1:]

    if not args:
        print("Usage:")
        print("  python -m pdf.merge file1.pdf file2.pdf ... output.pdf")
        print("  python -m pdf.merge -a <input_dir> <output.pdf>")
        sys.exit(1)

    if args[0] == "-a":
        if len(args) != 3:
            print("Error: When using -a, provide input directory and output file.")
            print("Example: python -m pdf.merge -a . merged-score.pdf")
            sys.exit(1)

        input_dir = args[1]
        output_path = args[2]

        if not os.path.isdir(input_dir):
            print(f"Error: '{input_dir}' is not a valid directory.")
            sys.exit(1)

        pdf_files = glob.glob(os.path.join(input_dir, "*.pdf"))
        if not pdf_files:
            print(f"No PDFs found in directory: {input_dir}")
            sys.exit(1)

        pdf_files.sort(key=get_score_order)
        merge_pdfs(pdf_files, output_path)

    else:
        if len(args) < 2:
            print("Error: Provide at least one input PDF and one output file.")
            print("Example: python -m pdf.merge Alto.pdf Tenor.pdf merged.pdf")
            sys.exit(1)
        *pdf_files, output_path = args
        merge_pdfs(pdf_files, output_path)
