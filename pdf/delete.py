import sys
import os
from pypdf import PdfReader, PdfWriter

def make_trimmed_filename(input_path):
    """Return a safe '_trimmed' version of the filename."""
    base, ext = os.path.splitext(input_path)
    candidate = f"{base}_trimmed{ext}"
    counter = 1
    while os.path.exists(candidate):
        candidate = f"{base}_trimmed({counter}){ext}"
        counter += 1
    return candidate

def delete_pages(input_path, pages_to_delete):
    reader = PdfReader(input_path)
    writer = PdfWriter()
    total_pages = len(reader.pages)

    pages_to_delete = set(pages_to_delete)
    print(f"Deleting pages: {sorted(pages_to_delete)} (out of {total_pages})")

    for i in range(total_pages):
        if (i + 1) not in pages_to_delete:
            writer.add_page(reader.pages[i])

    output_path = make_trimmed_filename(input_path)
    with open(output_path, "wb") as f:
        writer.write(f)

    print(f"Saved updated PDF to {output_path}")
    return output_path

def delete_main():
    args = sys.argv[1:]
    if len(args) < 2:
        print("Usage:")
        print("  python -m pdf.delete path/to/file.pdf 1 2 5 10")
        sys.exit(1)

    input_path = args[0]
    if not os.path.isfile(input_path):
        print(f"Error: File not found: {input_path}")
        sys.exit(1)

    try:
        pages_to_delete = [int(x) for x in args[1:]]
    except ValueError:
        print("Error: Page numbers must be integers.")
        sys.exit(1)

    delete_pages(input_path, pages_to_delete)

if __name__ == "__main__":
    delete_main()
