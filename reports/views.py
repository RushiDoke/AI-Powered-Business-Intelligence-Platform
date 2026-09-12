from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm

def generate_pdf_report(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="analysis_report.pdf"'
    
    c = canvas.Canvas(response, pagesize=A4)

    c.setFont("Times-Roman", 12)
   
    left_margin = 3.5 * cm
    top_margin = A4[1] - (2.5 * cm)
    
    c.drawString(left_margin, top_margin, "Business Intelligence Dashboard - Finalised Report")
    c.drawString(left_margin, top_margin - (1 * cm), "Dataset: Superstore (Optimised and Analysed)")
    c.drawString(left_margin, top_margin - (2 * cm), "Sales behaviour and forecast modelling results...")
    
    c.showPage()
    c.save()
    
    return response