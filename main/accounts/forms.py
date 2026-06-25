from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from accounts.models import ParentProfile, Role, StudentProfile, TutorProfile, User


class EmailAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].label = "Email"


class ParentRegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("email",)

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = Role.PARENT
        if commit:
            user.save()
            ParentProfile.objects.create(user=user)
        return user


class TutorRegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("email",)

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = Role.TUTOR
        if commit:
            user.save()
            TutorProfile.objects.create(user=user)
        return user


class StudentCreationForm(UserCreationForm):
    grade_level = forms.CharField(max_length=50, required=False)
    date_of_birth = forms.DateField(required=False)

    class Meta:
        model = User
        fields = ("email",)

    def save(self, commit=True, parent=None):
        if parent is None:
            raise ValueError("StudentCreationForm.save() requires a parent ParentProfile")
        user = super().save(commit=False)
        user.role = Role.STUDENT
        if commit:
            user.save()
            StudentProfile.objects.create(
                user=user,
                parent=parent,
                grade_level=self.cleaned_data.get("grade_level", ""),
                date_of_birth=self.cleaned_data.get("date_of_birth"),
            )
        return user
