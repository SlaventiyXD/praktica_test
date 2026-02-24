from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages
from .models import *

# Create your views here.

def login_view(request):
    if request.method == "POST":
        login_input = request.POST.get("login")
        password = request.POST.get("password")
        # Находим пользователя по логину в БД
        try:
            user = User.objects.get(login=login_input)
        except User.DoesNotExist:
            messages.error(request, "Неверный логин или пароль")
            return render(request, "login.html")

        # Сравниваем пароль
        if user.password == password:

            request.session['user_id'] = user.id
            request.session['user_login'] = user.login
            request.session['rol_name'] = user.rol.name

            # Перенаправляем по ролям
            if user.rol.name == "Администратор":
                return redirect("admin_page")
            elif user.rol.name == "Менеджер":
                return redirect("manager_page")
            elif user.rol.name == "Авторизированный клиент":
                return redirect("client_page")
            else:
                messages.error(request, "Роль не распознана")
                return redirect("login")
        else:
            messages.error(request, "Неверный логин или пароль")

    return render(request, "login.html")


def guest_view(request):
    tovars = Tovar.objects.all()
    return render(request, "guest.html", {
        'tovars': tovars
    })

@login_required
def client_view(request):
    return render(request, "client.html", {"user": request.user})

@login_required
def manager_view(request):
    return render(request, "manager.html", {"user": request.user})

@login_required
def admin_view(request):
    return render(request, "admin.html", {"user": request.user})


def logout_view(request):
    logout(request)
    return redirect("login")


