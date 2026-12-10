from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def calculate():
    x = 1
    return x

def say_hello(request):
    x = calculate()
    return render(request , 'hello.html' , {'name' : 'mustafa'})
    # return HttpResponse("Hello World")


def base_testing(request):
    context = {"tools" : ['Claude' , 'ChatGPT' , 'Deepseek' , 'seedance']}
    return render(request , 'base.html' , context)

