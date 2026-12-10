import sqlite3

# Task 1: Connect to the hospital database
conn = sqlite3.connect("hospital.db")
cursor = conn.cursor()
print("Task 1: Connected to 'hospital.db'.")

# Task 2: Create the patients table
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (
    patient_id INTEGER PRIMARY KEY,
    patient_name TEXT,
    age INTEGER,
    department TEXT
)
""")
conn.commit()
print("Task 2: Table 'patients' is ready.")

# Task 3: Add five patients
patients_data = [
    (201, "Anu", 24, "General"),
    (202, "Rahul", 36, "Cardiology"),
    (203, "Meera", 29, "Orthopedics"),
    (204, "John", 42, "General"),
    (205, "Soumya", 31, "ENT"),
]
cursor.executemany(
    "INSERT OR REPLACE INTO patients (patient_id, patient_name, age, department) VALUES (?, ?, ?, ?)",
    patients_data,
)
conn.commit()
print("Task 3: Five patient records added and committed.")

# Task 4: Display all patient details
print("\nTask 4: All patient records:")
cursor.execute("SELECT * FROM patients")
for row in cursor.fetchall():
    print(row)

# Task 5: Find a patient
print("\nTask 5: Find a patient by ID")
try:
    search_id = int(input("Enter Patient ID to search: ").strip())
    cursor.execute("SELECT * FROM patients WHERE patient_id = ?", (search_id,))
    patient = cursor.fetchone()
    if patient:
        print("Patient found:", patient)
    else:
        print("Patient not found")
except ValueError:
    print("Invalid input. Please enter a numeric Patient ID.")

# Task 6: Update patient information
cursor.execute(
    "UPDATE patients SET department = ? WHERE patient_id = ?",
    ("Cardiology", 204),
)
conn.commit()
cursor.execute("SELECT * FROM patients WHERE patient_id = ?", (204,))
print("\nTask 6: Updated record for Patient ID 204:", cursor.fetchone())

# Task 7: Delete a patient record
cursor.execute("DELETE FROM patients WHERE patient_id = ?", (205,))
conn.commit()
print("\nTask 7: Remaining patients after deleting Patient ID 205:")
cursor.execute("SELECT * FROM patients")
for row in cursor.fetchall():
    print(row)

# Task 8: Display patients from one department
print("\nTask 8: Patients in the 'General' department:")
cursor.execute("SELECT * FROM patients WHERE department = ?", ("General",))
for row in cursor.fetchall():
    print(row)

# Task 9: Test rollback
cursor.execute(
    "INSERT INTO patients (patient_id, patient_name, age, department) VALUES (?, ?, ?, ?)",
    (206, "Temporary", 40, "General"),
)
conn.rollback()
cursor.execute("SELECT * FROM patients WHERE patient_id = ?", (206,))
print("\nTask 9: Search result for Patient ID 206 after rollback:", cursor.fetchone())

# Task 10: Close the database
conn.close()
print("\nTask 10: Database connection closed.")
