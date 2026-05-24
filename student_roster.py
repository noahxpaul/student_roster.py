import sqlite3

DB_NAME = "school.db"


def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        grade INTEGER NOT NULL,
        gpa REAL
    )
    """)

    conn.commit()
    conn.close()


# CREATE
def add_student(name, grade, gpa):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, grade, gpa) VALUES (?, ?, ?)",
        (name, grade, gpa)
    )

    conn.commit()
    conn.close()


# READ ALL
def get_all_students():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()
    return students


# READ ONE
def get_student_by_id(student_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    conn.close()
    return student


# UPDATE
def update_student_gpa(student_id, new_gpa):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE students SET gpa = ? WHERE id = ?",
        (new_gpa, student_id)
    )

    conn.commit()
    conn.close()


# DELETE
def delete_student(student_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_table()

    # Clear existing data for repeatable testing
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students")
    conn.commit()
    conn.close()

    # CREATE - Add students
    add_student("Alice Johnson", 10, 3.8)
    add_student("Bob Smith", 11, 3.4)
    add_student("Charlie Brown", 12, 3.9)
    add_student("Diana Prince", 9, 4.0)

    print("=== ALL STUDENTS ===")
    for student in get_all_students():
        print(student)

    # READ one student
    print("\n=== STUDENT WITH ID 2 ===")
    print(get_student_by_id(2))

    # UPDATE
    update_student_gpa(2, 3.7)

    print("\n=== AFTER GPA UPDATE ===")
    print(get_student_by_id(2))

    # DELETE
    delete_student(3)

    print("\n=== AFTER DELETING STUDENT ID 3 ===")
    for student in get_all_students():
        print(student)