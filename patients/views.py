from django.shortcuts import render
from .models import Patient, Staff, Appointment, Ward, Invoice, MedicalRecord, Prescription, Medicine
from django.db import models
from .forms import AppointmentForm, InvoiceForm, PaymentForm
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from django.core.mail import send_mail
from decimal import Decimal
from django.db import transaction
from django.contrib import messages
from .models import Payment
from io import BytesIO
from reportlab.pdfgen import canvas
from django.http import HttpResponse
from .forms import MedicineForm
from openpyxl import Workbook

def dashboard(request):

    total_patients = Patient.objects.count()

    total_doctors = Staff.objects.filter(
        staff_type='doctor'
    ).count()

    total_appointments = Appointment.objects.count()

    total_wards = Ward.objects.count()

    recent_appointments = Appointment.objects.select_related(
        'patient', 'doctor'
    ).order_by(
        '-appointment_date', '-appointment_time'
    )[:5]

    recent_patients = Patient.objects.order_by('-id')[:5]

    appointment_status_data = Appointment.objects.values(
        'status'
    ).annotate(
        total=models.Count('id')
    ).order_by('status')

    appointment_chart_data = []

    for item in appointment_status_data:
        try:
            label = dict(
                Appointment._meta.get_field('status').choices
            ).get(item['status'], item['status'])
        except (AttributeError, TypeError):
            label = item['status']

        appointment_chart_data.append({
            'label': str(label),
            'total': item['total']
        })

    context = {
        'total_patients': total_patients,
        'total_doctors': total_doctors,
        'total_appointments': total_appointments,
        'total_wards': total_wards,
        'recent_appointments': recent_appointments,
        'recent_patients': recent_patients,
        'appointment_chart_data': appointment_chart_data,
    }

    return render(request, 'patients/dashboard.html', context)
def patient_list(request):
    query = request.GET.get('q', '')

    patients = Patient.objects.all()

    if query:
        patients = patients.filter(
            models.Q(first_name__icontains=query) |
            models.Q(last_name__icontains=query) |
            models.Q(patient_id__icontains=query) |
            models.Q(phone__icontains=query)
        )

    context = {
        'patients': patients,
        'query': query,
    }

    return render(request, 'patients/patient_list.html', context)
def appointment_list(request):
    appointments = Appointment.objects.select_related(
        'patient', 'doctor', 'department'
    ).all()

    status_choices = Appointment._meta.get_field(
        'status'
    ).choices

    context = {
        'appointments': appointments,
        'status_choices': status_choices,
    }

    return render(
        request,
        'patients/appointment_list.html',
        context
    )
def appointment_create(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)

        if form.is_valid():
            appointment = form.save()

            patient_email = getattr(
                appointment.patient, 'email', ''
            )

            if patient_email:
                send_mail(
                    'Appointment Confirmation',
                    (
                        f'Hello {appointment.patient}, '
                        f'your appointment is scheduled for '
                        f'{appointment.appointment_date} at '
                        f'{appointment.appointment_time}.'
                    ),
                    'hospital@example.com',
                    [patient_email],
                    fail_silently=True
                )

            return redirect('appointment_list')
    else:
        form = AppointmentForm()

    return render(
        request,
        'patients/appointment_form.html',
        {'form': form}
    )
def appointment_update_status(request, appointment_id):
    if request.method == 'POST':
        appointment = get_object_or_404(
            Appointment,
            id=appointment_id
        )

        new_status = request.POST.get('status')

        valid_statuses = {
            value
            for value, label in Appointment._meta.get_field(
                'status'
            ).choices
        }

        if new_status in valid_statuses:
            appointment.status = new_status
            appointment.save()

    return redirect('appointment_list')
def doctor_availability(request):
    doctors = Staff.objects.filter(
        staff_type='doctor',
        is_active=True
    )

    selected_doctor = request.GET.get('doctor')
    selected_date = request.GET.get('date')
    appointments = Appointment.objects.none()

    if selected_doctor and selected_date:
        appointments = Appointment.objects.filter(
            doctor_id=selected_doctor,
            appointment_date=selected_date
        ).exclude(status='cancelled')

    context = {
        'doctors': doctors,
        'appointments': appointments,
        'selected_doctor': selected_doctor,
        'selected_date': selected_date,
    }

    return render(
        request,
        'patients/doctor_availability.html',
        context
    )
def appointment_calendar(request):
    appointments = Appointment.objects.select_related(
        'patient', 'doctor', 'department'
    ).order_by('appointment_date', 'appointment_time')

    return render(
        request,
        'patients/appointment_calendar.html',
        {'appointments': appointments}
    )
def invoice_list(request):
    invoices = Invoice.objects.select_related(
        'patient'
    ).all().order_by('-issued_date')

    return render(
        request,
        'patients/invoice_list.html',
        {'invoices': invoices}
    )
def invoice_create(request):
    if request.method == 'POST':
        form = InvoiceForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('invoice_list')
    else:
        form = InvoiceForm()

    return render(
        request,
        'patients/invoice_form.html',
        {'form': form}
    )
def invoice_update_payment(request, invoice_id):
    if request.method == 'POST':
        invoice = get_object_or_404(
            Invoice,
            id=invoice_id
        )

        paid_amount = request.POST.get('paid_amount')

        try:
            paid_amount = float(paid_amount)

            if 0 <= paid_amount <= float(invoice.total_amount):
                invoice.paid_amount = paid_amount

                if paid_amount == 0:
                    invoice.payment_status = 'pending'
                elif paid_amount == float(invoice.total_amount):
                    invoice.payment_status = 'paid'
                else:
                    invoice.payment_status = 'partial'

                invoice.save()

        except (ValueError, TypeError):
            pass

    return redirect('invoice_list')
def record_payment(request, invoice_id):
    invoice = get_object_or_404(Invoice, id=invoice_id)
    payments = invoice.payments.all().order_by('-payment_date')
    if request.method == 'POST':
        form = PaymentForm(request.POST)

        if form.is_valid():
            amount = form.cleaned_data['amount']
            remaining = invoice.total_amount - invoice.paid_amount

            if amount <= 0 or amount > remaining:
                form.add_error(
                    'amount',
                    'Payment must be greater than zero and cannot exceed the remaining balance.'
                )
            else:
                with transaction.atomic():
                    payment = form.save(commit=False)
                    payment.invoice = invoice
                    payment.save()

                    invoice.paid_amount += amount

                    if invoice.paid_amount == invoice.total_amount:
                        invoice.payment_status = 'paid'
                    else:
                        invoice.payment_status = 'partial'

                    invoice.save()

                messages.success(request, 'Payment recorded successfully!')
                return redirect('invoice_list')
    else:
        form = PaymentForm()

    remaining_amount = invoice.total_amount - invoice.paid_amount

    return render(
    request,
    'patients/payment_form.html',
    {
        'form': form,
        'invoice': invoice,
        'remaining_amount': remaining_amount,
        'payments': payments,
    }
)
def invoice_pdf(request, invoice_id):
    invoice = get_object_or_404(Invoice, id=invoice_id)

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer)

    pdf.setTitle(f"Invoice {invoice.invoice_number}")

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(180, 800, "HOSPITAL INVOICE")

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, 750, f"Invoice Number: {invoice.invoice_number}")
    pdf.drawString(50, 725, f"Patient: {invoice.patient}")
    pdf.drawString(50, 700, f"Issued Date: {invoice.issued_date}")
    pdf.drawString(50, 675, f"Due Date: {invoice.due_date}")

    pdf.drawString(50, 630, f"Items: {invoice.items}")
    pdf.drawString(50, 600, f"Total Amount: Rs. {invoice.total_amount}")
    pdf.drawString(50, 575, f"Paid Amount: Rs. {invoice.paid_amount}")
    pdf.drawString(50, 550, f"Payment Status: {invoice.get_payment_status_display()}")

    pdf.showPage()
    pdf.save()

    buffer.seek(0)

    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = (
        f'attachment; filename="Invoice_{invoice.invoice_number}.pdf"'
    )

    return response
def medical_record_list(request):
    records = MedicalRecord.objects.select_related(
        'patient', 'doctor'
    ).all().order_by('-created_at')

    return render(
        request,
        'patients/medical_record_list.html',
        {'records': records}
    )
def prescription_list(request):
    prescriptions = Prescription.objects.select_related(
        'patient', 'doctor'
    ).prefetch_related(
        'items__medicine'
    ).all().order_by('-prescribed_date')

    return render(
        request,
        'patients/prescription_list.html',
        {'prescriptions': prescriptions}
    )
def medicine_list(request):
    medicines = Medicine.objects.all().order_by('name')

    return render(
        request,
        'patients/medicine_list.html',
        {'medicines': medicines}
    )
def medicine_create(request):
    if request.method == 'POST':
        form = MedicineForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Medicine added successfully!')
            return redirect('medicine_list')
    else:
        form = MedicineForm()

    return render(
        request,
        'patients/medicine_form.html',
        {'form': form}
    )
def medicine_update(request, medicine_id):
    medicine = get_object_or_404(Medicine, id=medicine_id)

    if request.method == 'POST':
        form = MedicineForm(request.POST, instance=medicine)

        if form.is_valid():
            form.save()
            messages.success(request, 'Medicine updated successfully!')
            return redirect('medicine_list')
    else:
        form = MedicineForm(instance=medicine)

    return render(
        request,
        'patients/medicine_form.html',
        {'form': form, 'medicine': medicine}
    )
def report_dashboard(request):
    context = {
        'total_patients': Patient.objects.count(),
        'total_appointments': Appointment.objects.count(),
        'total_medical_records': MedicalRecord.objects.count(),
        'total_prescriptions': Prescription.objects.count(),
        'total_medicines': Medicine.objects.count(),
        'low_stock_medicines': Medicine.objects.filter(stock__lte=10).count(),
        'total_invoices': Invoice.objects.count(),
    }

    return render(
        request,
        'patients/report_dashboard.html',
        context
    )
def export_reports_excel(request):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Hospital Reports"

    sheet.append(["Hospital Management System - Reports"])
    sheet.append(["Report", "Count"])

    sheet.append(["Total Patients", Patient.objects.count()])
    sheet.append(["Total Appointments", Appointment.objects.count()])
    sheet.append(["Medical Records", MedicalRecord.objects.count()])
    sheet.append(["Total Prescriptions", Prescription.objects.count()])
    sheet.append(["Total Medicines", Medicine.objects.count()])
    sheet.append([
        "Low Stock Medicines",
        Medicine.objects.filter(stock__lte=10).count()
    ])
    sheet.append(["Total Invoices", Invoice.objects.count()])

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response["Content-Disposition"] = 'attachment; filename="hospital_reports.xlsx"'

    workbook.save(response)
    return response
def staff_list(request):
    staff_members = Staff.objects.select_related(
        'user', 'department'
    ).all().order_by('staff_id')

    return render(
        request,
        'patients/staff_list.html',
        {'staff_members': staff_members}
    )


def ward_list(request):
    wards = Ward.objects.select_related(
        'department'
    ).all().order_by('ward_number')

    return render(
        request,
        'patients/ward_list.html',
        {'wards': wards}
    )