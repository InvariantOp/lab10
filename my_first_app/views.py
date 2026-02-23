from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.shortcuts import redirect


def hello_world(request, name="Guest"):
    age = request.GET.get("age", "unknown")

    response = HttpResponse(
        f"<h1>Hello, {name}! You are {age} years old.</h1>"
    )

    response.set_cookie("username", name)
    return response


def redirect_example(request):
    return redirect("/hello/DefaultUser/?age=20")


def json_example(request):
    data = {
        "name": "John",
        "age": 25
    }
    return JsonResponse(data)


def show_cookies(request):
    cookies = request.COOKIES
    return HttpResponse(f"<h2>Cookies: {cookies}</h2>")
