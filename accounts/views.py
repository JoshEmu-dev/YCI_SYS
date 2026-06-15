from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import get_object_or_404, redirect


def login_as_user(request, user_id):

    if not request.user.is_superuser:
        return redirect('login')

    user = get_object_or_404(
        User,
        id=user_id
    )

    login(request, user)

    if user.user_type == 'LECTURER':
        return redirect('lecturer_dashboard')

    elif user.user_type == 'STUDENT':
        return redirect('student_dashboard')

    return redirect('admin_dashboard')


def login_view(request):

    if request.user.is_authenticated:

        if request.user.is_superuser:
            return redirect('admin_dashboard')

        elif request.user.user_type == 'LECTURER':
            return redirect('lecturer_dashboard')

        elif request.user.user_type == 'STUDENT':
            return redirect('student_dashboard')

        elif request.user.user_type == 'PARENT':
            return redirect('parent_dashboard')

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            if user.is_superuser:
                return redirect('admin_dashboard')

            elif user.user_type == 'LECTURER':
                return redirect('lecturer_dashboard')

            elif user.user_type == 'STUDENT':
                return redirect('student_dashboard')

            elif user.user_type == 'PARENT':
                return redirect('parent_dashboard')

        else:
            messages.error(
                request,
                "Invalid username or password."
            )

    return render(request, "accounts/login.html")


def logout_view(request):
    logout(request)
    messages.success(
        request,
        ""
    )
    return redirect('login')