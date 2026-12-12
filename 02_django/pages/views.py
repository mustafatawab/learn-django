from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Todos
from django.shortcuts import render

def home(request):
    # return HttpResponse("This is home route")
    context = {
        "username": "Mustafa",
        "site_title": "My Practice Site",
        "completed_lessons": 3,
        "is_logged_in": True,
        "tools" : [
            "Cursor", "Claude Code", "Codex", "Antigravity", "OpenCode"
        ]
    }
    return render(request=request, template_name="pages/home.html", context=context)


@api_view(["GET"])
def product_list(request):
    return Response("Working.....")

@api_view(["GET"])
def product_detail(request, id):
    try:
        return Response(id)
    except Todos.DoesNotExist:
        return Response( status=status.HTTP_404_NOT_FOUND)