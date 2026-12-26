import os
from django.shortcuts import render, redirect
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse , JsonResponse
from .models import Dataset
from .services import process_and_analyze
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm


def dashboard(request):
    dataset = Dataset.objects.last()
    
    if dataset:
        filepath = dataset.file.path
        kpis, chart_data, anomalies = process_and_analyze(filepath)
    else:
        kpis, chart_data, anomalies = {}, {'labels': [], 'values': []}, []

    context = {
        'kpis': kpis,
        'chart_labels': chart_data.get('labels', []),
        'chart_values': chart_data.get('values', []),
        'anomalies': anomalies
    }
    return render(request, 'core/dashboard.html', context)

def upload_dataset(request):
    if request.method == 'POST' and request.FILES.get('file'):
        file = request.FILES['file']
        from .models import User
        user, _ = User.objects.get_or_create(username='admin', role='ADMIN')
        if not file.name.lower().endswith(('.csv', '.xlsx', '.xls')):
            return render(request, 'core/upload.html', {'error': 'Please upload a CSV or Excel file.'})
        dataset = Dataset.objects.create(name=file.name, file=file, uploaded_by=user)
        try:
            process_and_analyze(dataset.file.path)
        except Exception:
            # Remove files that cannot be analysed, so the dashboard keeps working
            dataset.file.delete(save=False)
            dataset.delete()
            return render(request, 'core/upload.html', {'error': 'Could not analyse this file. Check the column names and values.'})
        return redirect('dashboard')
    return render(request, 'core/upload.html')

def generate_report(request):
    """Dynamic PDF Report Generation matching strict layout specifications."""
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = (
        'attachment; filename="Business_Intelligence_Report.pdf"'
    )

    c = canvas.Canvas(response, pagesize=A4)

    c.setFont("Times-Roman", 12)

    left_margin = 3.5 * cm
    top_margin = A4[1] - (2.5 * cm)
    line_spacing = 0.7 * cm

    dataset = Dataset.objects.last()

    if dataset:
        filepath = dataset.file.path
        kpis, chart_data, anomalies = process_and_analyze(filepath)

        c.drawString(
            left_margin,
            top_margin,
            "Business Intelligence - Finalised Analytical Report"
        )

        c.drawString(
            left_margin,
            top_margin - line_spacing,
            f"Dataset Analysed: {dataset.name}"
        )

        c.drawString(
            left_margin,
            top_margin - (2 * line_spacing),
            "-" * 60
        )

        c.drawString(
            left_margin,
            top_margin - (4 * line_spacing),
            "Executive Summary:"
        )

        c.drawString(
            left_margin,
            top_margin - (5 * line_spacing),
            f"Total Sales: ${kpis.get('total_sales', 0):,.2f}"
        )

        c.drawString(
            left_margin,
            top_margin - (6 * line_spacing),
            f"Net Profit: ${kpis.get('total_profit', 0):,.2f}"
        )

        c.drawString(
            left_margin,
            top_margin - (7 * line_spacing),
            f"Average Discount: {kpis.get('avg_discount', 0):.1f}%"
        )

        c.drawString(
            left_margin,
            top_margin - (8 * line_spacing),
            f"30-Day Predictive Forecast: ${kpis.get('forecast', 0):,.2f}"
        )

        c.drawString(
            left_margin,
            top_margin - (10 * line_spacing),
            "AI Anomaly Detection Insights:"
        )

        if anomalies:
            c.drawString(
                left_margin,
                top_margin - (11 * line_spacing),
                f"Flagged {len(anomalies)} highly irregular transactions requiring review."
            )
        else:
            c.drawString(
                left_margin,
                top_margin - (11 * line_spacing),
                "No significant anomalies were flagged in the current behaviour."
            )

    else:
        c.drawString(
            left_margin,
            top_margin,
            "Business Intelligence - Finalised Analytical Report"
        )

        c.drawString(
            left_margin,
            top_margin - line_spacing,
            "Status: No dataset has been uploaded to the platform yet."
        )

    c.showPage()
    c.save()

    return response