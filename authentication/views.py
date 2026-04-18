from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout, get_user_model
from django.contrib import messages
from django.contrib.auth.models import User
import logging 
logger  = logging.getLogger(__name__)

def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")


        if password != confirm_password:
            messages.error(request, "Parol mos emas")
            return redirect("register")
        
        if User.objects.filter(email=email).exists():
            messages.error(request, "Bu email allaqachon mavjud!")
            return redirect("register")
        
        user = User.objects.create_user(email=email, username=username, password=password)
        user.save()

        user = authenticate(request, username=username, password=password)
        if user is not None:
            messages.success(request, "Siz tizimga kirdingiz")
            return redirect("home")

        messages.error(request, "Nomalum xato")
        return redirect('register')


    return render(request, "register.html")


def login(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()
        if not username:
            logger.warning("username bosh iltimos qaytadan takshirib ko`ring")
            messages.error(request, "username bosh qolgan")
            return redirect("login")
        
        try:
            user = User.objects.get(username=username)
            if user.is_superuser:
                auth_login(request, user)
                logger.info("admin tizimga kirdi")
                return redirect("home")
            else:
                if not password:
                    logger.warning({username}, "parol bosh qaytadan urinib ko`ring")
                    return redirect("login")
                
            user = authenticate(username=username, password=password)
            if user:
                auth_login(request, user)
                messages.success(request, "siz tizimga kirdingiz")
                return redirect("home")
            else:
                logger.warning({username}, "login qilishda nomalum hato")
                return redirect("login")
        except User.DoesNotExist:
            logger.warning({username}, "login qilishda hato bor")
            return redirect("login")


    return render(request, "login.html")