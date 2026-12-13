from django.db import models

# Create your models here.


class details(models.Model):
    emp_id = models.IntegerField(unique=True)
    emp_name = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    salary = models.FloatField()
    join_date = models.DateField()

