# SQLite Job Tracker - Python CRUD Project
import sqlite3

def main():
    connection = sqlite3.connect("jobs.db")
    cursor = connection.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY,
        company TEXT NOT NULL,
        position TEXT NOT NULL,
        salary INTEGER NOT NULL CHECK (salary >= 0)
    )""")
    connection.commit()

    try:
        while True:
            print("\n1. Add job\n2. List jobs\n3. Update salary\n4. Delete job\n5. Exit")
            choice = input("Choose: ")
            try:
                if choice == "1":
                    company = input("Company: ").strip()
                    position = input("Position: ").strip()
                    salary = int(input("Annual salary: "))
                    if not company or not position or salary < 0:
                        print("Invalid job details.")
                        continue
                    cursor.execute("INSERT INTO jobs (company, position, salary) VALUES (?, ?, ?)",
                                   (company, position, salary))
                    connection.commit()
                    print("Job added.")
                elif choice == "2":
                    cursor.execute("SELECT * FROM jobs ORDER BY id")
                    for job in cursor.fetchall():
                        print(f"{job[0]} | {job[1]} | {job[2]} | ${job[3]:,}")
                elif choice == "3":
                    job_id = int(input("Job ID: "))
                    salary = int(input("New salary: "))
                    if salary < 0:
                        print("Salary cannot be negative.")
                        continue
                    cursor.execute("UPDATE jobs SET salary = ? WHERE id = ?", (salary, job_id))
                    connection.commit()
                    print("Updated." if cursor.rowcount else "Job not found.")
                elif choice == "4":
                    job_id = int(input("Job ID: "))
                    cursor.execute("DELETE FROM jobs WHERE id = ?", (job_id,))
                    connection.commit()
                    print("Deleted." if cursor.rowcount else "Job not found.")
                elif choice == "5":
                    break
                else:
                    print("Invalid choice.")
            except ValueError:
                print("Please enter a valid number.")
    finally:
        connection.close()

if __name__ == "__main__":
    main()
