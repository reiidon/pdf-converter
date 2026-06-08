import streamlit as st
from docx import Document
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import io

st.set_page_config(page_title="Document to PDF Converter")

st.title("📄 Document to PDF Converter")

st.write("Upload a .txt or .docx file and download it as PDF.")

uploaded_file = st.file_uploader(
    "Choose a file",
    type=["txt", "docx"]
)


def read_file(file):
    if file.name.endswith(".txt"):
        return file.read().decode("utf-8")

    elif file.name.endswith(".docx"):
        doc = Document(file)

        text = ""

        for para in doc.paragraphs:
            text += para.text + "\n"

        return text


def convert_to_pdf(text):
    buffer = io.BytesIO()

    pdf = canvas.Canvas(buffer, pagesize=letter)

    x = 50
    y = 750

    for line in text.split("\n"):
        pdf.drawString(x, y, line)
        y -= 15

        if y < 50:
            pdf.showPage()
            y = 750

    pdf.save()

    buffer.seek(0)

    return buffer


if uploaded_file is not None:

    text_content = read_file(uploaded_file)

    st.subheader("Preview")

    st.text(text_content[:500])

    pdf_file = convert_to_pdf(text_content)

    st.download_button(
        label="Download PDF",
        data=pdf_file,
        file_name="converted.pdf",
        mime="application/pdf"
    )