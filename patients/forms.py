from django import forms
from .models import Appointment, Invoice, Payment, Medicine


class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment

        fields = [
            'patient',
            'doctor',
            'department',
            'appointment_date',
            'appointment_time',
            'symptoms',
        ]

        widgets = {
            'appointment_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'appointment_time': forms.TimeInput(
                attrs={'type': 'time'}
            ),
            'symptoms': forms.Textarea(
                attrs={'rows': 3}
            ),
        }

    def clean(self):
        cleaned_data = super().clean()

        doctor = cleaned_data.get('doctor')
        appointment_date = cleaned_data.get('appointment_date')
        appointment_time = cleaned_data.get('appointment_time')

        if doctor and appointment_date and appointment_time:

            existing = Appointment.objects.filter(
                doctor=doctor,
                appointment_date=appointment_date,
                appointment_time=appointment_time
            ).exclude(status='cancelled')

            if self.instance.pk:
                existing = existing.exclude(
                    pk=self.instance.pk
                )

            if existing.exists():
                raise forms.ValidationError(
                    "This doctor already has an appointment "
                    "at the selected date and time."
                )

        return cleaned_data


class InvoiceForm(forms.ModelForm):

    class Meta:
        model = Invoice

        fields = [
            'patient',
            'invoice_number',
            'total_amount',
            'paid_amount',
            'payment_status',
            'due_date',
            'payment_date',
            'items',
        ]

        widgets = {
            'due_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'payment_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }
class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['amount', 'payment_method', 'notes']
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 3}),
        }
class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = [
            'name',
            'generic_name',
            'category',
            'manufacturer',
            'price',
            'stock',
            'expiry_date',
        ]
        widgets = {
            'expiry_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }