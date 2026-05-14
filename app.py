from preprocessing import TrafilaturaExtractor, PyMuPDFExtractor, ContentType, ChunkDocument, ProcessedDocument, RawDocument
import requests
import uuid
from datetime import datetime, timezone
def main():
    pdfExtract = PyMuPDFExtractor()
    htmlExtract = TrafilaturaExtractor()
    doc = requests.get("https://downloads.ctfassets.net/rt5zmd3ipxai/2fH4CkiLXjHGAT4jbLQhJX/3cf72697de6ed8e9fabecd269f354101/MSAH-ultimate-guide-to-dog-care.pdf?utm_source=chatgpt.com")
    raw_doc = RawDocument(
        id=str(uuid.uuid4()),
        source_name="example",
        source_url="https://downloads.ctfassets.net/rt5zmd3ipxai/2fH4CkiLXjHGAT4jbLQhJX/3cf72697de6ed8e9fabecd269f354101/MSAH-ultimate-guide-to-dog-care.pdf?utm_source=chatgpt.com",
        content_type=ContentType.pdf,
        raw_content=doc.content,
        fetched_at=datetime.now(tz=timezone.utc),
        content_hash="",
    )
    processed_doc = pdfExtract.extract(raw_doc)
    print(processed_doc.markdown_content)

if __name__ == "__main__":
    main()