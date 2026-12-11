from django.shortcuts import render
from django.http import HttpResponse
from store.models import Product
from django.contrib.contenttypes.models import ContentType
from tags.models import TaggedItem
from store.models import Product


def calculate():
    x = 1
    return x

def say_hello(request):
    # queryset = Product.objects.filter()
    # x = calculate()

    queryset = Product.objects.all()
    queryset[0]
    list(queryset)
    
    TaggedItem.objects.get_tags_for(Product, 1)

    
    return render(request , 'hello.html' , {'name' : 'mustafa' , 'tags' : list(query_set)})
    # return HttpResponse("Hello World")


def base_testing(request):
    context = {"tools" : ['Claude' , 'ChatGPT' , 'Deepseek' , 'seedance']}
    return render(request , 'base.html' , context)

