from django.shortcuts import render
from django.shortcuts import redirect
from django.contrib.auth import (
    authenticate,
    login,
    logout
)

from django.contrib.auth.models import Group


def ensure_groups_exist():
    """Create required groups if they don't exist"""
    Group.objects.get_or_create(name="Admin")
    Group.objects.get_or_create(name="Teacher")
    Group.objects.get_or_create(name="Student")


def login_view(request):
    ensure_groups_exist()

    if request.user.is_authenticated:
        return redirect("/")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("/")
        else:
            context = {
                "error": "Invalid username or password"
            }
            return render(
                request,
                "accounts/login.html",
                context
            )

    return render(
        request,
        "accounts/login.html"
    )


def logout_view(request):
    logout(request)
    return redirect("/accounts/login/")