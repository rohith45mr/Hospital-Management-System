from flask import Flask, render_template, request, redirect
import mysql.connector
import webbrowser
from threading import Timer

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Rohith@45",
        database="hospital_management"
    )

@app.route("/")
def index():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT COUNT(*) AS total FROM patients")
    patients = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) AS total FROM doctors")
    doctors = cursor.fetchone()["total"]

    cursor.close()
    conn.close()

    return render_template(
        "index.html",
        patients=patients,
        doctors=doctors
    )

@app.route("/patients", methods=["GET", "POST"])
def patients():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        sql = """
        INSERT INTO patients (name, age, gender, phone, address)
        VALUES (%s, %s, %s, %s, %s)
        """
        values = (
            request.form["name"],
            request.form["age"],
            request.form["gender"],
            request.form["phone"],
            request.form["address"]
        )
        cursor.execute(sql, values)
        conn.commit()
        return redirect("/patients")

    cursor.execute("SELECT * FROM patients")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("patients.html", patients=data)

@app.route("/delete_patient/<int:patient_id>")
def delete_patient(patient_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM patients WHERE patient_id = %s", (patient_id,))
    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/patients")

@app.route("/doctors", methods=["GET", "POST"])
def doctors():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        sql = """
        INSERT INTO doctors (name, specialization, phone, schedule)
        VALUES (%s, %s, %s, %s)
        """
        values = (
            request.form["name"],
            request.form["specialization"],
            request.form["phone"],
            request.form["schedule"]
        )
        cursor.execute(sql, values)
        conn.commit()
        return redirect("/doctors")

    cursor.execute("SELECT * FROM doctors")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("doctors.html", doctors=data)

@app.route("/appointments", methods=["GET", "POST"])
def appointments():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        sql = """
        INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time)
        VALUES (%s, %s, %s, %s)
        """
        values = (
            request.form["patient_id"],
            request.form["doctor_id"],
            request.form["appointment_date"],
            request.form["appointment_time"]
        )
        cursor.execute(sql, values)
        conn.commit()
        return redirect("/appointments")

    cursor.execute("SELECT * FROM patients")
    patients = cursor.fetchall()

    cursor.execute("SELECT * FROM doctors")
    doctors = cursor.fetchall()

    cursor.execute("""
        SELECT appointments.*, patients.name AS patient_name, doctors.name AS doctor_name
        FROM appointments
        JOIN patients ON appointments.patient_id = patients.patient_id
        JOIN doctors ON appointments.doctor_id = doctors.doctor_id
    """)
    appointments = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "appointments.html",
        appointments=appointments,
        patients=patients,
        doctors=doctors
    )

@app.route("/medical_records", methods=["GET", "POST"])
def medical_records():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        sql = """
        INSERT INTO medical_records (patient_id, diagnosis, treatment, record_date)
        VALUES (%s, %s, %s, %s)
        """
        values = (
            request.form["patient_id"],
            request.form["diagnosis"],
            request.form["treatment"],
            request.form["record_date"]
        )
        cursor.execute(sql, values)
        conn.commit()
        return redirect("/medical_records")

    cursor.execute("SELECT * FROM patients")
    patients = cursor.fetchall()

    cursor.execute("""
        SELECT medical_records.*, patients.name AS patient_name
        FROM medical_records
        JOIN patients ON medical_records.patient_id = patients.patient_id
    """)
    records = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "medical_records.html",
        records=records,
        patients=patients
    )

@app.route("/billing", methods=["GET", "POST"])
def billing():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        sql = """
        INSERT INTO bills (patient_id, amount, payment_status, bill_date)
        VALUES (%s, %s, %s, %s)
        """
        values = (
            request.form["patient_id"],
            request.form["amount"],
            request.form["payment_status"],
            request.form["bill_date"]
        )
        cursor.execute(sql, values)
        conn.commit()
        return redirect("/billing")

    cursor.execute("SELECT * FROM patients")
    patients = cursor.fetchall()

    cursor.execute("""
        SELECT bills.*, patients.name AS patient_name
        FROM bills
        JOIN patients ON bills.patient_id = patients.patient_id
    """)
    bills = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("billing.html", bills=bills, patients=patients)

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")

if __name__ == "__main__":
    Timer(1, open_browser).start()
    app.run(debug=True, use_reloader=False)