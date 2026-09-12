from django.urls import path
from . import views

urlpatterns = [
    path('',views.dashboard, name='dashboard'),
    path('upload/',views.upload_dataset, name='upload'),
    path('report/pdf/',views.generate_report, name='generate_report'),
]
