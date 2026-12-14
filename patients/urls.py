from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('patients/', views.patient_list, name='patient_list'),
    path('appointments/', views.appointment_list, name='appointment_list'),
    path('appointments/add/',views.appointment_create,name='appointment_create'),
    path('appointments/<int:appointment_id>/status/',views.appointment_update_status,name='appointment_update_status'),
    path('doctor-availability/',views.doctor_availability,name='doctor_availability'),
    path('appointment-calendar/',views.appointment_calendar,name='appointment_calendar'),
    path('billing/',views.invoice_list,name='invoice_list'),
    path('billing/add/',views.invoice_create,name='invoice_create'),
    path('billing/<int:invoice_id>/payment/',views.invoice_update_payment,name='invoice_update_payment'),
    path('billing/<int:invoice_id>/record-payment/',views.record_payment,name='record_payment'),
    path('billing/<int:invoice_id>/pdf/',views.invoice_pdf,name='invoice_pdf'),
    path('medical-records/',views.medical_record_list,name='medical_record_list'),
    path('prescriptions/',views.prescription_list,name='prescription_list'),
    path('pharmacy/',views.medicine_list,name='medicine_list'),
    path('pharmacy/add/',views.medicine_create,name='medicine_create'),
    path('pharmacy/edit/<int:medicine_id>/',views.medicine_update,name='medicine_update'),
    path('reports/',views.report_dashboard,name='report_dashboard'),
    path('reports/export/',views.export_reports_excel,name='export_reports_excel'),
    path('staff/', views.staff_list, name='staff_list'),
    path('wards/', views.ward_list, name='ward_list'),
]