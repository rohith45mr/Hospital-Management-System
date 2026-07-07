CREATE DATABASE hospital_management;
USE hospital_management;

CREATE TABLE patients (
    patient_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    gender VARCHAR(20) NOT NULL,
    phone VARCHAR(15),
    address VARCHAR(200)
);

CREATE TABLE doctors (
    doctor_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    specialization VARCHAR(100) NOT NULL,
    phone VARCHAR(15),
    schedule VARCHAR(100)
);

CREATE TABLE appointments (
    appointment_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    doctor_id INT,
    appointment_date DATE,
    appointment_time TIME,
    status VARCHAR(30) DEFAULT 'Scheduled',
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id),
    FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id)
);

CREATE TABLE medical_records (
    record_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    diagnosis VARCHAR(255),
    treatment VARCHAR(255),
    record_date DATE,
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
);

CREATE TABLE bills (
    bill_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    amount DECIMAL(10,2),
    payment_status VARCHAR(30) DEFAULT 'Pending',
    bill_date DATE,
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
);

INSERT INTO patients (name, age, gender, phone, address) VALUES
('Ravi Kumar', 35, 'Male', '9876543210', 'Chennai'),
('Anita Sharma', 28, 'Female', '9876501234', 'Bangalore'),
('John Mathew', 42, 'Male', '9123456780', 'Hyderabad');

INSERT INTO doctors (name, specialization, phone, schedule) VALUES
('Dr. Meena', 'Cardiology', '9000011111', 'Mon-Fri 10AM-2PM'),
('Dr. Arjun', 'Orthopedics', '9000022222', 'Mon-Sat 3PM-7PM'),
('Dr. Priya', 'General Medicine', '9000033333', 'Daily 9AM-1PM');

INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, status) VALUES
(1, 1, '2026-05-18', '10:30:00', 'Scheduled'),
(2, 3, '2026-05-19', '11:00:00', 'Scheduled');

INSERT INTO medical_records (patient_id, diagnosis, treatment, record_date) VALUES
(1, 'High Blood Pressure', 'Medication and diet control', '2026-05-16'),
(2, 'Fever', 'Paracetamol and rest', '2026-05-16');

INSERT INTO bills (patient_id, amount, payment_status, bill_date) VALUES
(1, 1500.00, 'Paid', '2026-05-16'),
(2, 800.00, 'Pending', '2026-05-16');
use hospital_management;
select * from patients;