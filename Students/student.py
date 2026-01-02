from db_connection import get_connection
def add_student(name, email, course):
    con = get_connection()
    cursor = con.cursor()
    sql = "INSERT INTO students (name, email, course) VALUES (%s, %s, %s)"
    cursor.execute(sql, (name, email, course))
    con.commit()
    print("Student Added Successfully")
    con.close()
def view_students():
    con = get_connection()
    cursor = con.cursor()
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(row)
    con.close()
def delete_student(student_id):
    con = get_connection()
    cursor = con.cursor()
    sql = "DELETE FROM students WHERE id=%s"
    cursor.execute(sql, (student_id,))
    con.commit()
    print("Student Deleted")
    con.close()
