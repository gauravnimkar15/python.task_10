
import datetime

class Department:
    def __init__(self, name):
        self.name = name
        self.doctors = {}

    def add_doctor(self, doctor):
        self.doctors[doctor.doctor_id] = doctor

class Doctor:
    def __init__(self, doctor_id, name, specialization, department):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.department = department

class Patient:
    def __init__(self, patient_id, name, age, gender, address):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.address = address
        self.status = "Admitted"
        self.admission_date = datetime.date.today()

class Appointment:
    def __init__(self, appointment_id, patient, doctor, date):
        self.appointment_id = appointment_id
        self.patient = patient
        self.doctor = doctor
        self.date = datetime.datetime.strptime(date, "%Y-%m-%d").date()

class Prescription:
    def __init__(self, prescription_id, patient, doctor, medicines, dosage):
        self.prescription_id = prescription_id
        self.patient = patient
        self.doctor = doctor
        self.medicines = medicines
        self.dosage = dosage

class Bill:
    def __init__(self, bill_id, patient, services, amount):
        self.bill_id = bill_id
        self.patient = patient
        self.services = services
        self.amount = amount
        self.paid = False

class Hospital:
    def __init__(self, name):
        self.name = name
        self.departments = {}
        self.doctors = {}
        self.patients = {}
        self.appointments = []
        self.prescriptions = []
        self.bills = []
        self._appointment_id_counter = 0
        self._prescription_id_counter = 0
        self._bill_id_counter = 0

    def add_department(self, name):
        if name not in self.departments:
            dept = Department(name)
            self.departments[name] = dept
            print(f"Department {name} added.")
            return dept
        else:
            print(f"Department {name} already exists.")
            return self.departments[name]

    def register_doctor(self, doctor_id, name, specialization, department_name):
        if department_name in self.departments:
            department = self.departments[department_name]
            doctor = Doctor(doctor_id, name, specialization, department)
            self.doctors[doctor_id] = doctor
            department.add_doctor(doctor)
            print(f"Doctor {name} registered in {department_name}.")
            return doctor
        else:
            print(f"Department {department_name} not found.")
            return None

    def admit_patient(self, patient_id, name, age, gender, address):
        if patient_id not in self.patients:
            patient = Patient(patient_id, name, age, gender, address)
            self.patients[patient_id] = patient
            print(f"Patient {name} admitted.")
            return patient
        else:
            print(f"Patient {name} (ID: {patient_id}) already admitted.")
            return self.patients[patient_id]

    def schedule_appointment(self, patient_id, doctor_id, date):
        patient = self.patients.get(patient_id)
        doctor = self.doctors.get(doctor_id)
        if patient and doctor:
            self._appointment_id_counter += 1
            appointment = Appointment(self._appointment_id_counter, patient, doctor, date)
            self.appointments.append(appointment)
            print(f"Appointment scheduled for {patient.name} with Dr. {doctor.name} on {date}.")
            return appointment
        else:
            print("Patient or Doctor not found.")
            return None

    def issue_prescription(self, patient_id, doctor_id, medicines, dosage):
        patient = self.patients.get(patient_id)
        doctor = self.doctors.get(doctor_id)
        if patient and doctor:
            self._prescription_id_counter += 1
            prescription = Prescription(self._prescription_id_counter, patient, doctor, medicines, dosage)
            self.prescriptions.append(prescription)
            print(f"Prescription issued for {patient.name} by Dr. {doctor.name}.")
            return prescription
        else:
            print("Patient or Doctor not found.")
            return None

    def create_bill(self, patient_id, services, amount):
        patient = self.patients.get(patient_id)
        if patient:
            self._bill_id_counter += 1
            bill = Bill(self._bill_id_counter, patient, services, amount)
            self.bills.append(bill)
            print(f"Bill created for {patient.name} for ${amount}.")
            return bill
        else:
            print("Patient not found.")
            return None

    def pay_bill(self, bill_id):
        for bill in self.bills:
            if bill.bill_id == bill_id:
                bill.paid = True
                print(f"Bill {bill_id} for {bill.patient.name} marked as paid.")
                return True
        print(f"Bill {bill_id} not found.")
        return False
