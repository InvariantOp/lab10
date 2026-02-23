from django.urls import path
from . import views

urlpatterns = [
    path("page1/", views.page_one),
    path("page2/", views.page_two),
]
