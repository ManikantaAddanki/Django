from django.shortcuts import render

# Create your views here.


from myapp.models import details


def employee_records(request):

    data = details.objects.all

    return render(request, "Apptemp/new.html", {"data": data})
