
from django.http import HttpResponse
import MySQLdb


# 1. Prime numbers between 20 and 40
def prime(request):
    l = []

    for x in range(20, 40):
        for y in range(2, x):
            if x % y == 0:
                break
        else:
            l.append(x)

    return HttpResponse(
        f"<h1>Prime numbers between 20 and 40 = {l}</h1>"
    )


# 2. Create Database
def create_db(request):
    try:
        con = MySQLdb.connect(
            host="localhost",
            user="root",
            password="manikanta@556"
        )

        cursor = con.cursor()

        sql = "CREATE DATABASE IF NOT EXISTS DjangoDB"
        cursor.execute(sql)

        con.close()

        return HttpResponse(
            "<h1 style='color:green'>Database created successfully</h1>"
        )

    except Exception as e:
        return HttpResponse(
            f"<h1 style='color:red'>{e}</h1>"
        )


# 3. Create Student Table
def create_table(request):
    try:
        con = MySQLdb.connect(
            host="localhost",
            user="root",
            password="manikanta@556",
            database="DjangoDB"
        )

        cursor = con.cursor()

        # Remove old table if it exists
        cursor.execute("DROP TABLE IF EXISTS Student")

        sql = """
        CREATE TABLE Student (
            std_id INT PRIMARY KEY,
            std_name VARCHAR(50),
            std_age INT,
            email VARCHAR(100),
            city VARCHAR(100)
        )
        """

        cursor.execute(sql)

        con.close()

        return HttpResponse(
            "<h1 style='color:green'>Student table created successfully</h1>"
        )

    except Exception as e:
        return HttpResponse(
            f"<h1 style='color:red'>{e}</h1>"
        )


# 4. Insert Student Records

def insert_records(request):
    try:
        con = MySQLdb.connect(
            host="localhost",
            user="root",
            password="manikanta@556",
            database="DjangoDB"
        )

        cursor = con.cursor()

        cursor.execute("SELECT COUNT(*) FROM Student")
        count = cursor.fetchone()[0]

        if count > 0:
            con.close()
            return HttpResponse(
                "<h1 style='color:red'>Records already exist!</h1>"
            )

        sql = """
        INSERT INTO Student
        (std_id, std_name, std_age, email, city)
        VALUES
        (1, 'Manikanta', 22, 'manikanta29@gmail.com', 'Hyderabad'),
        (2, 'Praveen', 25, 'praveen27@gmail.com', 'Vijayawada'),
        (3, 'Harini', 28, 'harini24@gmail.com', 'Guntur'),
        (4, 'Sruthi', 32, 'sruthi05@gmail.com', 'Vizag'),
        (5, 'Rushi', 30, 'rushi12@gmail.com', 'Hyderabad')
        """

        cursor.execute(sql)
        con.commit()
        con.close()

        return HttpResponse(
            "<h1 style='color:green'>Records inserted successfully</h1>"
        )

    except Exception as e:
        return HttpResponse(f"<h1 style='color:red'>{e}</h1>")