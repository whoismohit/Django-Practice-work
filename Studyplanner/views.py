from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
# functions or classes are mapped to urls

def index(request):
    return HttpResponse("Welcome to Study TimeTable")

def monday(request):
    return HttpResponse("Today I am Learning Data Science")

def weekly_timetable(request,day):
    text = ""
    if day == "monday":
        text = "I will learn Data Science"
    elif day == "tuesday":
        text = "I will be learning Big Data"
    return HttpResponse(text)
