from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages

def login(request):
    return render(request, "login.html")

def register(request):
    return render(request, "register.html")