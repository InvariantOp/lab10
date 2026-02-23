from django.shortcuts import render
from django.http import HttpResponse


def page_one(request):
    return HttpResponse("<h1>Nested Page One</h1>")


def page_two(request):
    return HttpResponse("<h1>Nested Page Two</h1>")

