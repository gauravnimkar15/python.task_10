
from hospital_mang import Hospital


def create_demo_hospital():
    h = Hospital("City General Hospital")
    h.add_department("Cardiology")
    h.add_department("Neurology")
    h.register_doctor("D1", "Mr Somesh", "Cardiologist", "Cardiology")
    h.register_doctor("D2", "Mr Badal", "Neurologist", "Neurology")
    h.admit_patient("P1", "Mr Sumit", 30, "Male", "123 Maple St")
    h.admit_patient("P2", "Mr Mohit", 25, "Female", "456 Oak Ave")
    h.schedule_appointment("P1", "D1", "2026-02-15")
    h.issue_prescription("P1", "D1", ["Aspirin", "Lipitor"], "1 tab daily")
    h.create_bill("P1", ["Consultation", "ECG"], 200.0)
    return h


def format_table(rows, headers):
    if not rows:
        return ""
    widths = [max(len(str(x)) for x in col) for col in zip(*([headers] + rows))]
    header_line = ' | '.join(h.ljust(w) for h, w in zip(headers, widths))
    sep = '-+-'.join('-' * w for w in widths)
    out = header_line + "\n" + sep + "\n"
    for r in rows:
        out += ' | '.join(str(c).ljust(w) for c, w in zip(r, widths)) + "\n"
    return out


def print_summary(h):
    print(f"\n=== {h.name} Summary ===\n")

    print("Departments:")
    for dname, dept in h.departments.items():
        print(f"- {dname} ({len(dept.doctors)} doctors)")

    print("\nDoctors:")
    doc_rows = []
    for did, doc in h.doctors.items():
        dept_name = getattr(doc.department, 'name', str(doc.department))
        doc_rows.append([did, doc.name, doc.specialization, dept_name])
    print(format_table(doc_rows, ["ID", "Name", "Specialization", "Department"]))

    print("\nPatients:")
    pat_rows = []
    for pid, p in h.patients.items():
        pat_rows.append([pid, p.name, p.age, p.status, p.admission_date])
    print(format_table(pat_rows, ["ID", "Name", "Age", "Status", "Admission Date"]))

    print("\nAppointments:")
    appt_rows = []
    for appt in h.appointments:
        appt_rows.append([appt.date, appt.doctor.name, appt.patient.name])
    if appt_rows:
        print(format_table(appt_rows, ["Date", "Doctor", "Patient"]))
    else:
        print("No appointments.")

    print("\nPrescriptions:")
    pres_rows = []
    for pres in h.prescriptions:
        pres_rows.append([pres.prescription_id, pres.patient.name, pres.doctor.name, ", ".join(pres.medicines)])
    if pres_rows:
        print(format_table(pres_rows, ["ID", "Patient", "Doctor", "Medicines"]))
    else:
        print("No prescriptions.")

    print("\nBills:")
    bill_rows = []
    for b in h.bills:
        bill_rows.append([b.bill_id, b.patient.name, f"${b.amount}", "Paid" if b.paid else "Unpaid"])
    if bill_rows:
        print(format_table(bill_rows, ["ID", "Patient", "Amount", "Status"]))
    else:
        print("No bills.")

    print("\n=== End Summary ===\n")


def main():
    h = create_demo_hospital()
    print_summary(h)
    print("For interactive menu use: python main.py")


if __name__ == "__main__":
    main()
