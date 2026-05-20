from reportlab.pdfgen import canvas

c=canvas.Canvas("NewCreated.pdf")
c.setFont("Helvetica-Bold",50)

c.drawString(0,0,"Hello it is new String created using reportlab...")
c.showPage()
c.setFont("Helvetica-Bold",50)

c.drawString(0,0,"Hello it is new String created using reportlab...")
c.save()
