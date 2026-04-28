import streamlit as st
from docx import Document
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import io

st.title("Simple PDF Converter")

uploaded_file = st.file_uploader("Upload .txt or .docx", type=["txt", "docx"])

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
    c = canvas.Canvas(buffer, pagesize=letter)

    x = 50
    y = 750

    for line in text.split("\n"):
        c.drawString(x, y, line)
        y -= 15
        if y < 50:
            c.showPage()
            y = 750

    c.save()
    buffer.seek(0)
    return buffer

if uploaded_file:
    content = read_file(uploaded_file)

    st.text("Preview:")
    st.write(content[:300])

    pdf = convert_to_pdf(content)

    st.download_button("Download PDF", pdf, "output.pdf")