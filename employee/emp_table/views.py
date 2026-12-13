from django.shortcuts import render

# Create your views here.

from emp_table.models import details


def emp_details(request, emp_id, emp_name, emp_salary, join_date):

    data = [emp_id, emp_name, emp_salary, join_date]

    return render(request, "app_temp/home.html", {"data": data})



import mysql.connector
def emp_details(request):

    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="manikanta@556",
        database="pdbc_102"
    )

    cur = con.cursor()

    cur.execute("SELECT * FROM employee")

    data = cur.fetchall()

    cur.close()
    con.close()

    return render(request, "app_temp/index.html", {"data": data})