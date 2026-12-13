from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def welcome(request,name,pinnumber):

    return HttpResponse(f"<h1> {name} {pinnumber} welcome to Django third class </h1>")


import MySQLdb


def insert_records(request,std_id,std_name,std_age,email,city):
    try:
        con = MySQLdb.connect(
            host="localhost",
            user="root",
            password="manikanta@556",
            database="DjangoDB"
        )


        sql = f"""
        INSERT INTO Student
        (std_id, std_name, std_age, email, city)
        VALUES({std_id},'{std_name}',{std_age},'{email}','{city}')"""
        cursor = con.cursor()
        cursor.execute(sql)
        con.commit()
        con.close()

        return HttpResponse(
            "<h1 style='color:green'>Records inserted successfully</h1>"
        )

    except Exception as e:
        return HttpResponse(f"<h1 style='color:red'>{e}</h1>")


def student(request, name, age, city):

    html = f"""
    <h2>Student Records</h2>

    <table border="1" cellpadding="10">
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Age</th>
            <th>City</th>
        </tr>

        <tr>
            <td>1</td>
            <td>{name}</td>
            <td>{age}</td>
            <td>{city}</td>
        </tr>
    </table>
    """

    return HttpResponse(html)