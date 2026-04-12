from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import io

def create_pdf(cv_data: dict):
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter

    # Sarlavha
    p.setFont("Helvetica-Bold", 20)
    p.drawString(100, height - 50, cv_data['full_name'])
    
    p.setFont("Helvetica", 12)
    p.drawString(100, height - 70, cv_data['email'])
    
    # Tajriba qismi
    p.setFont("Helvetica-Bold", 14)
    p.drawString(100, height - 110, "Professional Experience:")
    
    p.setFont("Helvetica", 11)
    # Matn uzun bo'lsa, qatorga bo'lish mantiqi kerak bo'ladi
    text_object = p.beginText(100, height - 130)
    text_object.setLeading(14)
    text_object.textLines(cv_data['experience'])
    p.drawText(text_object)

    p.showPage()
    p.save()
    
    buffer.seek(0)
    return buffer