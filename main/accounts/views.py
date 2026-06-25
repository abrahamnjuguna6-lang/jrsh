from django.contrib.auth import login as auth_login
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render

from accounts.decorators import role_required
from accounts.forms import (
    EmailAuthenticationForm,
    ParentRegistrationForm,
    StudentCreationForm,
    TutorRegistrationForm,
)


def home_view(request):
    return render(request, "accounts/index.html")


class EmailLoginView(LoginView):
    authentication_form = EmailAuthenticationForm
    template_name = "accounts/login.html"


class EmailLogoutView(LogoutView):
    pass


def parent_register_view(request):
    if request.method == "POST":
        form = ParentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect("login")
    else:
        form = ParentRegistrationForm()
    return render(request, "accounts/register_parent.html", {"form": form})


def tutor_register_view(request):
    if request.method == "POST":
        form = TutorRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect("login")
    else:
        form = TutorRegistrationForm()
    return render(request, "accounts/register_tutor.html", {"form": form})


@role_required("parent")
def student_create_view(request):
    parent_profile = request.user.parent_profile
    if request.method == "POST":
        form = StudentCreationForm(request.POST)
        if form.is_valid():
            form.save(parent=parent_profile)
            return redirect("login")
    else:
        form = StudentCreationForm()
    return render(request, "accounts/student_create.html", {"form": form})
