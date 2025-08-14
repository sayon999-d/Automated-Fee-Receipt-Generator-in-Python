from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_receipt(name, amount, receipt_no):
    c = canvas.Canvas(f"receipt_{receipt_no}.pdf", pagesize=A4)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(100, 800, "Institution Name")
    c.setFont("Helvetica", 12)
    c.drawString(100, 770, f"Receipt No: {receipt_no}")
    c.drawString(100, 750, f"Name: {name}")
    c.drawString(100, 730, f"Amount Paid: ₹{amount}")
    c.drawString(100, 710, "Payment Method: Cash")
    c.save()

generate_receipt("John Doe", 5000, "001")