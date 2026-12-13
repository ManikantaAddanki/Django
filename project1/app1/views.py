from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def first(request):
    return HttpResponse("<h1 style = 'color:red'>Django First Class</h1>")


def even(request):

    l = []
    for x in range(10,20):
        if x%2==0:
            l.append(x)
            
            return HttpResponse(f"Even num b/t 10 to 20 = {l}")