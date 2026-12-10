import sqlite3

# Part A - Task 1, 2 & 3: Database Setup and Initial Data Insertion
def initialize_database():
    conn = sqlite3.connect("wildcare.db")
    cursor = conn.cursor()
    print("Successfully connected to wildcare.db")

    # Task 2: Create Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS rescued_animals (
            animal_id INTEGER PRIMARY KEY,
            animal_name TEXT,
            species TEXT,
            age INTEGER,
            rescue_location TEXT,
            health_status TEXT,
            release_status TEXT
        )
    """)

    # Task 3: Insert Initial Records (INSERT OR IGNORE avoids duplicate IDs on rerun)
    initial_animals = [
        (101, "Leo", "Lion", 5, "Mysuru", "Injured", "Under Care"),
        (102, "Kiki", "Monkey", 3, "Bengaluru", "Recovering", "Under Care"),
        (103, "Rio", "Parrot", 2, "Mandya", "Healthy", "Released"),
        (104, "Bruno", "Bear", 7, "Hassan", "Injured", "Under Care"),
        (105, "Max", "Deer", 4, "Mysuru", "Recovering", "Under Care"),
        (106, "Coco", "Elephant", 8, "Kodagu", "Healthy", "Under Care"),
        (107, "Rocky", "Leopard", 6, "Chamarajanagar", "Injured", "Under Care"),
        (108, "Tweety", "Eagle", 2, "Bengaluru", "Healthy", "Released")
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO rescued_animals 
        (animal_id, animal_name, species, age, rescue_location, health_status, release_status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, initial_animals)

    conn.commit()
    return conn, cursor


# Menu Option 1: Add New Animal
def add_animal(conn, cursor):
    print("\n--- Add New Animal ---")
    try:
        animal_id = int(input("Enter Animal ID: "))
        name = input("Enter Animal Name: ").strip()
        species = input("Enter Species: ").strip()
        age = int(input("Enter Age (in years): "))
        location = input("Enter Rescue Location: ").strip()
        health = input("Enter Health Status (Injured/Recovering/Healthy): ").strip().title()
        release = input("Enter Release Status (Under Care/Released): ").strip().title()

        cursor.execute("""
            INSERT INTO rescued_animals 
            (animal_id, animal_name, species, age, rescue_location, health_status, release_status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (animal_id, name, species, age, location, health, release))
        
        conn.commit()
        print("Animal record added successfully!")
    except sqlite3.IntegrityError:
        print("Error: An animal with this ID already exists.")
    except ValueError:
        print("Invalid input! ID and Age must be numbers.")


# Part B - Task 4: View All Animals
def view_all_animals(cursor):
    print("\n--- All Rescued Animals ---")
    cursor.execute("SELECT animal_id, animal_name, species, health_status, release_status FROM rescued_animals")
    records = cursor.fetchall()

    if not records:
        print("No animal records found.")
    else:
        print(f"{'ID':<6} {'Name':<12} {'Species':<12} {'Health':<14} {'Release Status'}")
        print("-" * 60)
        for row in records:
            print(f"{row[0]:<6} {row[1]:<12} {row[2]:<12} {row[3]:<14} {row[4]}")


# Part B - Task 5a: Search Animal by ID
def search_by_id(cursor):
    print("\n--- Search Animal by ID ---")
    try:
        animal_id = int(input("Enter Animal ID to search: "))
        cursor.execute("SELECT * FROM rescued_animals WHERE animal_id = ?", (animal_id,))
        record = cursor.fetchone()

        if record:
            print(f"\nID: {record[0]} | Name: {record[1]} | Species: {record[2]} | "
                  f"Age: {record[3]} | Location: {record[4]} | Health: {record[5]} | Release: {record[6]}")
        else:
            print("No animal found with that ID.")
    except ValueError:
        print("Invalid input! Please enter a numeric ID.")


# Part B - Task 5b: Search Animals by Species
def search_by_species(cursor):
    print("\n--- Search Animals by Species ---")
    species = input("Enter Species to search: ").strip()
    cursor.execute("SELECT * FROM rescued_animals WHERE LOWER(species) = LOWER(?)", (species,))
    records = cursor.fetchall()

    if records:
        print(f"\nFound {len(records)} matching record(s):")
        for row in records:
            print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[3]} | Location: {row[4]} | "
                  f"Health: {row[5]} | Release: {row[6]}")
    else:
        print(f"No animals found belonging to species '{species}'.")


# Part B - Task 6: Filter Animals by Health Condition
def filter_by_health(cursor):
    print("\n--- Filter by Health Status ---")
    status = input("Enter Health Status (Injured / Recovering / Healthy): ").strip()
    cursor.execute("SELECT * FROM rescued_animals WHERE LOWER(health_status) = LOWER(?)", (status,))
    records = cursor.fetchall()

    print(f"\nTotal matching animals: {len(records)}")
    if records:
        for row in records:
            print(f"ID: {row[0]} | Name: {row[1]} | Species: {row[2]} | Release: {row[6]}")
    else:
        print("No records match this health status.")


# Part C - Task 7: Update Animal Health Status
def update_health_status(conn, cursor):
    print("\n--- Update Animal Health Status ---")
    try:
        animal_id = int(input("Enter Animal ID: "))
        new_health = input("Enter New Health Status (Injured / Recovering / Healthy): ").strip().title()

        cursor.execute("UPDATE rescued_animals SET health_status = ? WHERE animal_id = ?", (new_health, animal_id))
        conn.commit()

        if cursor.rowcount > 0:
            print("Health status updated successfully! Updated record:")
            cursor.execute("SELECT * FROM rescued_animals WHERE animal_id = ?", (animal_id,))
            row = cursor.fetchone()
            print(f"ID: {row[0]} | Name: {row[1]} | Species: {row[2]} | Health: {row[5]} | Release: {row[6]}")
        else:
            print("Animal ID not found.")
    except ValueError:
        print("Invalid input! Please enter a numeric ID.")


# Part C - Task 8: Release an Animal
def release_animal(conn, cursor):
    print("\n--- Release an Animal ---")
    try:
        animal_id = int(input("Enter Animal ID to release: "))
        cursor.execute("SELECT animal_name, health_status, release_status FROM rescued_animals WHERE animal_id = ?", (animal_id,))
        record = cursor.fetchone()

        if not record:
            print("Animal ID not found.")
            return

        name, health, release = record
        if release == "Released":
            print(f"{name} (ID {animal_id}) has already been released.")
        elif health.lower() == "healthy":
            cursor.execute("UPDATE rescued_animals SET release_status = 'Released' WHERE animal_id = ?", (animal_id,))
            conn.commit()
            print(f"Success! {name} (ID {animal_id}) has been released into its natural habitat.")
        else:
            print(f"Warning: Cannot release {name} (ID {animal_id}). Current health status is '{health}'. "
                  f"Animal must be 'Healthy' before release.")
    except ValueError:
        print("Invalid input! Please enter a numeric ID.")


# Part C - Task 9: Delete an Incorrect Record
def delete_animal(conn, cursor):
    print("\n--- Delete Animal Record ---")
    try:
        animal_id = int(input("Enter Animal ID to delete: "))
        cursor.execute("SELECT animal_name, species FROM rescued_animals WHERE animal_id = ?", (animal_id,))
        record = cursor.fetchone()

        if not record:
            print("Error: Animal ID does not exist.")
            return

        confirm = input(f"Are you sure you want to delete {record[0]} ({record[1]}, ID {animal_id})? (yes/no): ").strip().lower()
        if confirm == "yes":
            cursor.execute("DELETE FROM rescued_animals WHERE animal_id = ?", (animal_id,))
            conn.commit()
            if cursor.rowcount > 0:
                print("Record deleted successfully.")
        else:
            print("Deletion cancelled.")
    except ValueError:
        print("Invalid input! Please enter a numeric ID.")


# Part D - Task 10: Generate Wildlife Rescue Summary
def view_summary(cursor):
    print("\n--- Wildlife Rescue Summary ---")
    cursor.execute("SELECT COUNT(*) FROM rescued_animals")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM rescued_animals WHERE LOWER(health_status) = 'injured'")
    injured = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM rescued_animals WHERE LOWER(health_status) = 'recovering'")
    recovering = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM rescued_animals WHERE LOWER(health_status) = 'healthy'")
    healthy = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM rescued_animals WHERE LOWER(release_status) = 'released'")
    released = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM rescued_animals WHERE LOWER(release_status) = 'under care'")
    under_care = cursor.fetchone()[0]

    print(f"Total Rescued Animals  : {total}")
    print(f"Injured Animals        : {injured}")
    print(f"Recovering Animals     : {recovering}")
    print(f"Healthy Animals        : {healthy}")
    print(f"Already Released       : {released}")
    print(f"Currently Under Care   : {under_care}")


# Part D - Task 11: Display Location-Wise Rescue Statistics
def view_location_stats(cursor):
    print("\n--- Location-Wise Rescue Statistics ---")
    cursor.execute("""
        SELECT rescue_location, COUNT(*) as total 
        FROM rescued_animals 
        GROUP BY rescue_location 
        ORDER BY total DESC
    """)
    records = cursor.fetchall()

    if not records:
        print("No data available.")
    else:
        print(f"{'Location':<20} {'Rescued Count'}")
        print("-" * 35)
        for location, count in records:
            print(f"{location:<20} {count}")


# Part D - Task 12: Menu-Driven Application
def main():
    conn, cursor = initialize_database()

    while True:
        print("\n========== WILDCARE RESCUE SYSTEM ==========")
        print("1. Add New Animal")
        print("2. View All Animals")
        print("3. Search Animal by ID")
        print("4. Search Animals by Species")
        print("5. Filter Animals by Health Status")
        print("6. Update Animal Health Status")
        print("7. Release an Animal")
        print("8. Delete Animal Record")
        print("9. View Wildlife Rescue Summary")
        print("10. View Location-wise Statistics")
        print("11. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_animal(conn, cursor)
        elif choice == "2":
            view_all_animals(cursor)
        elif choice == "3":
            search_by_id(cursor)
        elif choice == "4":
            search_by_species(cursor)
        elif choice == "5":
            filter_by_health(cursor)
        elif choice == "6":
            update_health_status(conn, cursor)
        elif choice == "7":
            release_animal(conn, cursor)
        elif choice == "8":
            delete_animal(conn, cursor)
        elif choice == "9":
            view_summary(cursor)
        elif choice == "10":
            view_location_stats(cursor)
        elif choice == "11":
            conn.close()
            print("Database connection closed. Exiting WildCare Rescue System. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 11.")


if __name__ == "__main__":
    main()