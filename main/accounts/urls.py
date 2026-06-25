from django.urls import path

from accounts import views

urlpatterns = [
    path("login/", views.EmailLoginView.as_view(), name="login"),
    path("logout/", views.EmailLogoutView.as_view(), name="logout"),
    path("register/parent/", views.parent_register_view, name="register-parent"),
    path("register/tutor/", views.tutor_register_view, name="register-tutor"),
    path("students/create/", views.student_create_view, name="student-create"),
]
