from django.contrib import admin
from .models import Patient, Department, Staff, Ward, Appointment, Admission, Invoice, MedicalRecord, Medicine, Prescription, PrescriptionItem, Payment

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('patient_id', 'first_name', 'last_name', 'phone', 'gender')
    search_fields = ('patient_id', 'first_name', 'last_name', 'phone')
    list_filter = ('gender', 'blood_group')
@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'head_of_department')
    search_fields = ('name', 'code')
@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ('staff_id', 'user', 'staff_type', 'department', 'phone', 'is_active')
    search_fields = ('staff_id', 'user__first_name', 'user__last_name')
    list_filter = ('staff_type', 'department', 'is_active')
@admin.register(Ward)
class WardAdmin(admin.ModelAdmin):
    list_display = ('ward_number', 'ward_type', 'department', 'capacity', 'available_beds', 'is_active')
    search_fields = ('ward_number', 'ward_type')
    list_filter = ('ward_type', 'department', 'is_active')
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'department', 'appointment_date', 'appointment_time', 'status')
    search_fields = ('patient__first_name', 'patient__last_name', 'doctor__user__first_name')
    list_filter = ('status', 'department', 'appointment_date')
@admin.register(Admission)
class AdmissionAdmin(admin.ModelAdmin):
    list_display = ('patient', 'ward', 'doctor', 'admission_date', 'discharge_date', 'is_discharged')
    search_fields = ('patient__first_name', 'patient__last_name', 'doctor__user__first_name')
    list_filter = ('is_discharged', 'admission_date')
@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_number', 'patient', 'total_amount', 'paid_amount', 'payment_status', 'due_date')
    search_fields = ('invoice_number', 'patient__first_name', 'patient__last_name')
    list_filter = ('payment_status', 'issued_date')
@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'record_date', 'diagnosis')
    search_fields = ('patient__first_name', 'patient__last_name', 'diagnosis')
    list_filter = ('record_date',)
@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ('name', 'generic_name', 'category', 'manufacturer', 'price', 'stock', 'expiry_date')
    search_fields = ('name', 'generic_name', 'manufacturer')
    list_filter = ('category', 'manufacturer')
class PrescriptionItemInline(admin.TabularInline):
    model = PrescriptionItem
    extra = 1


@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'appointment', 'prescribed_date')
    search_fields = ('patient__first_name', 'patient__last_name', 'doctor__user__first_name')
    list_filter = ('prescribed_date',)
    inlines = [PrescriptionItemInline]


@admin.register(PrescriptionItem)
class PrescriptionItemAdmin(admin.ModelAdmin):
    list_display = ('prescription', 'medicine', 'dosage', 'frequency', 'duration')
    search_fields = ('medicine__name',)
admin.site.register(Payment)
