from pathlib import Path
pdf_path = Path(r"c:\Users\HP\OneDrive\Desktop\Space_Exploration\Space_Exploration_SQL_Project.pdf")
if not pdf_path.exists():
    print("PDF not found:", pdf_path)
    raise SystemExit(1)

try:
    from pypdf import PdfReader as Reader
    print('using pypdf')
except Exception:
    try:
        from PyPDF2 import PdfReader as Reader
        print('using PyPDF2')
    except Exception as e:
        print('No PDF library available:', e)
        raise

reader = Reader(str(pdf_path))
pages = []
for i, page in enumerate(reader.pages, start=1):
    txt = page.extract_text() or ""
    pages.append(txt)
out = Path('extracted_pdf.txt')
out.write_text('\n\n===PAGE===\n'.join(pages), encoding='utf-8')
print(f'Wrote {len(pages)} pages to {out.resolve()}')
