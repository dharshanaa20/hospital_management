from datetime import date, time
from decimal import Decimal

from django.test import TestCase
from django.contrib.auth.models import User

from .models import (
    Department,
    Patient,
    Staff,
    Ward,
    Appointment,
    Admission,
    Invoice,
    MedicalRecord,
    Medicine,
    Prescription,
    PrescriptionItem,
    Payment,
)


class HospitalModelTests(TestCase):

    def setUp(self):
        # Create a user
        self.user = User.objects.create_user(
            username="doctor1",
            password="testpassword123",
            first_name="Arun",
            last_name="Kannan"
        )

        # Create department
        self.department = Department.objects.create(
            name="Cardiology",
            code="CARD",
            description="Heart care department",
            head_of_department=self.user
        )

        # Create patient
        self.patient = Patient.objects.create(
            patient_id="PAT001",
            first_name="Rahul",
            last_name="Kumar",
            date_of_birth=date(2000, 5, 15),
            gender="M",
            blood_group="O+",
            phone="9876543210",
            email="rahul@example.com",
            address="Chennai",
            emergency_contact="9876543211",
            emergency_contact_name="Family Member"
        )

        # Create staff member
        self.staff = Staff.objects.create(
            user=self.user,
            staff_id="DOC001",
            staff_type="doctor",
            department=self.department,
            gender="M",
            date_of_birth=date(1990, 3, 10),
            phone="9876543212",
            address="Chennai",
            qualification="MBBS",
            experience=5,
            specialization="Cardiology"
        )

        # Create ward
        self.ward = Ward.objects.create(
            ward_number="WARD001",
            ward_type="General",
            department=self.department,
            capacity=20,
            available_beds=15
        )

    def test_department_creation(self):
        self.assertEqual(self.department.name, "Cardiology")
        self.assertEqual(str(self.department), "Cardiology")

    def test_patient_creation(self):
        self.assertEqual(self.patient.patient_id, "PAT001")
        self.assertEqual(
            self.patient.get_full_name(),
            "Rahul Kumar"
        )
        self.assertEqual(self.patient.gender, "M")

    def test_patient_string_representation(self):
        self.assertEqual(
            str(self.patient),
            "Rahul Kumar (PAT001)"
        )

    def test_staff_creation(self):
        self.assertEqual(self.staff.staff_id, "DOC001")
        self.assertEqual(self.staff.staff_type, "doctor")
        self.assertTrue(self.staff.is_active)

    def test_staff_string_representation(self):
        self.assertEqual(
            str(self.staff),
            "Arun Kannan (Doctor)"
        )

    def test_ward_creation(self):
        self.assertEqual(self.ward.ward_number, "WARD001")
        self.assertEqual(self.ward.capacity, 20)
        self.assertEqual(self.ward.available_beds, 15)

    def test_appointment_creation(self):
        appointment = Appointment.objects.create(
            patient=self.patient,
            doctor=self.staff,
            department=self.department,
            appointment_date=date(2026, 12, 20),
            appointment_time=time(10, 30),
            symptoms="Chest discomfort"
        )

        self.assertEqual(appointment.status, "scheduled")
        self.assertEqual(appointment.patient, self.patient)

    def test_appointment_string_representation(self):
        appointment = Appointment.objects.create(
            patient=self.patient,
            doctor=self.staff,
            department=self.department,
            appointment_date=date(2026, 12, 20),
            appointment_time=time(11, 0),
            symptoms="Routine checkup"
        )

        self.assertIn("Rahul Kumar", str(appointment))

    def test_admission_creation(self):
        admission = Admission.objects.create(
            patient=self.patient,
            ward=self.ward,
            doctor=self.staff,
            admission_date=date(2026, 12, 14),
            reason="Medical observation"
        )

        self.assertFalse(admission.is_discharged)
        self.assertEqual(admission.patient, self.patient)

    def test_invoice_creation(self):
        invoice = Invoice.objects.create(
            patient=self.patient,
            invoice_number="INV001",
            total_amount=Decimal("5000.00"),
            paid_amount=Decimal("1000.00"),
            due_date=date(2026, 12, 30),
            items="Consultation and treatment"
        )

        self.assertEqual(invoice.payment_status, "pending")
        self.assertEqual(invoice.total_amount, Decimal("5000.00"))
        self.assertEqual(str(invoice), "INV001")

    def test_medical_record_creation(self):
        record = MedicalRecord.objects.create(
            patient=self.patient,
            doctor=self.staff,
            diagnosis="General checkup",
            treatment="Routine treatment",
            prescription="Rest and follow-up"
        )

        self.assertEqual(record.patient, self.patient)
        self.assertEqual(record.diagnosis, "General checkup")

    def test_medicine_creation(self):
        medicine = Medicine.objects.create(
            name="Paracetamol",
            generic_name="Acetaminophen",
            category="Pain Relief",
            manufacturer="ABC Pharma",
            price=Decimal("25.00"),
            stock=100,
            expiry_date=date(2027, 12, 31)
        )

        self.assertEqual(medicine.name, "Paracetamol")
        self.assertEqual(medicine.stock, 100)
        self.assertEqual(str(medicine), "Paracetamol")

    def test_prescription_creation(self):
        prescription = Prescription.objects.create(
            patient=self.patient,
            doctor=self.staff,
            notes="Take medicines as prescribed"
        )

        self.assertEqual(prescription.patient, self.patient)
        self.assertIsNone(prescription.appointment)

    def test_prescription_item_creation(self):
        prescription = Prescription.objects.create(
            patient=self.patient,
            doctor=self.staff
        )

        medicine = Medicine.objects.create(
            name="Paracetamol",
            category="Pain Relief",
            manufacturer="ABC Pharma",
            price=Decimal("25.00"),
            stock=100,
            expiry_date=date(2027, 12, 31)
        )

        item = PrescriptionItem.objects.create(
            prescription=prescription,
            medicine=medicine,
            dosage="500 mg",
            frequency="Twice daily",
            duration="5 days",
            instructions="After food"
        )

        self.assertEqual(item.medicine.name, "Paracetamol")
        self.assertEqual(item.prescription, prescription)

    def test_payment_creation(self):
        invoice = Invoice.objects.create(
            patient=self.patient,
            invoice_number="INV002",
            total_amount=Decimal("3000.00"),
            due_date=date(2026, 12, 30),
            items="Consultation"
        )

        payment = Payment.objects.create(
            invoice=invoice,
            amount=Decimal("1000.00"),
            payment_method="Cash",
            notes="First payment"
        )

        self.assertEqual(payment.amount, Decimal("1000.00"))
        self.assertEqual(payment.invoice, invoice)

    def test_patient_appointment_relationship(self):
        Appointment.objects.create(
            patient=self.patient,
            doctor=self.staff,
            department=self.department,
            appointment_date=date(2026, 12, 20),
            appointment_time=time(10, 0),
            symptoms="Regular checkup"
        )

        self.assertEqual(self.patient.appointments.count(), 1)

    def test_invoice_payment_relationship(self):
        invoice = Invoice.objects.create(
            patient=self.patient,
            invoice_number="INV003",
            total_amount=Decimal("2000.00"),
            due_date=date(2026, 12, 30),
            items="Treatment"
        )

        Payment.objects.create(
            invoice=invoice,
            amount=Decimal("500.00"),
            payment_method="UPI"
        )

        self.assertEqual(invoice.payments.count(), 1)