from docx import Document


def extract_text_from_docx(docx_file):

    doc = Document(docx_file)

    full_text = []

    # Extract paragraphs
    for para in doc.paragraphs:
        text = para.text.strip()

        if text:
            full_text.append(text)

    # Extract tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:

                text = cell.text.strip()

                if text:
                    full_text.append(text)

    return "\n".join(full_text)