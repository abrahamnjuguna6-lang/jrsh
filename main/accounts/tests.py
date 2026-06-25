from django.http import HttpResponse
from django.test import RequestFactory, TestCase
from django.urls import reverse

from accounts.decorators import role_required
from accounts.forms import (
    EmailAuthenticationForm,
    ParentRegistrationForm,
    StudentCreationForm,
    TutorRegistrationForm,
)
from accounts.models import ParentProfile, Role, StudentProfile, TutorProfile, User


class UserManagerTests(TestCase):
    def test_create_user_sets_role_and_password(self):
        user = User.objects.create_user(email="parent@example.com", password="pw12345!", role=Role.PARENT)
        self.assertEqual(user.email, "parent@example.com")
        self.assertEqual(user.role, Role.PARENT)
        self.assertTrue(user.check_password("pw12345!"))
        self.assertFalse(user.is_staff)

    def test_create_user_without_email_raises(self):
        with self.assertRaises(ValueError):
            User.objects.create_user(email="", password="pw12345!")

    def test_create_superuser_sets_admin_role(self):
        admin = User.objects.create_superuser(email="admin@example.com", password="pw12345!")
        self.assertEqual(admin.role, Role.ADMIN)
        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.is_superuser)


class RegistrationFormTests(TestCase):
    def test_parent_registration_creates_user_and_profile(self):
        form = ParentRegistrationForm(
            data={"email": "parent@example.com", "password1": "pw12345!", "password2": "pw12345!"}
        )
        self.assertTrue(form.is_valid(), form.errors)
        user = form.save()
        self.assertEqual(user.role, Role.PARENT)
        self.assertTrue(ParentProfile.objects.filter(user=user).exists())

    def test_tutor_registration_creates_user_and_profile(self):
        form = TutorRegistrationForm(
            data={"email": "tutor@example.com", "password1": "pw12345!", "password2": "pw12345!"}
        )
        self.assertTrue(form.is_valid(), form.errors)
        user = form.save()
        self.assertEqual(user.role, Role.TUTOR)
        self.assertTrue(TutorProfile.objects.filter(user=user, verification_status="pending").exists())

    def test_student_creation_requires_parent(self):
        form = StudentCreationForm(
            data={"email": "student@example.com", "password1": "pw12345!", "password2": "pw12345!"}
        )
        self.assertTrue(form.is_valid(), form.errors)
        with self.assertRaises(ValueError):
            form.save()

    def test_student_creation_links_to_parent(self):
        parent_user = User.objects.create_user(email="parent2@example.com", password="pw12345!", role=Role.PARENT)
        parent_profile = ParentProfile.objects.create(user=parent_user)

        form = StudentCreationForm(
            data={
                "email": "student2@example.com",
                "password1": "pw12345!",
                "password2": "pw12345!",
                "grade_level": "5th",
            }
        )
        self.assertTrue(form.is_valid(), form.errors)
        student_user = form.save(parent=parent_profile)
        self.assertEqual(student_user.role, Role.STUDENT)
        profile = StudentProfile.objects.get(user=student_user)
        self.assertEqual(profile.parent, parent_profile)
        self.assertEqual(profile.grade_level, "5th")


class LoginLogoutViewTests(TestCase):
    """
    Login/logout success and logout both redirect without ever rendering a
    template, so they're safe to exercise through the real view. A failed
    login re-renders the (not-yet-built) login template, so that path is
    verified against the form directly instead.
    """

    def setUp(self):
        self.user = User.objects.create_user(email="user@example.com", password="pw12345!", role=Role.PARENT)

    def test_login_succeeds_with_correct_credentials(self):
        response = self.client.post(
            reverse("login"), {"username": "user@example.com", "password": "pw12345!"}
        )
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_login_form_rejects_wrong_password(self):
        form = EmailAuthenticationForm(data={"username": "user@example.com", "password": "wrong-password"})
        self.assertFalse(form.is_valid())

    def test_logout_clears_session(self):
        self.client.login(username="user@example.com", password="pw12345!")
        self.client.post(reverse("logout"))
        response = self.client.get("/")
        self.assertFalse(response.wsgi_request.user.is_authenticated)


class StudentCreateViewAccessTests(TestCase):
    """
    Anonymous (redirect) and wrong-role (403) both short-circuit before the
    view body renders anything, so they're tested through the real URL. The
    success path is tested against the decorator directly via a dummy view,
    since the real view's GET branch renders a template that doesn't exist
    yet (templates are out of scope for this task).
    """

    def setUp(self):
        self.parent_user = User.objects.create_user(email="parent3@example.com", password="pw12345!", role=Role.PARENT)
        ParentProfile.objects.create(user=self.parent_user)
        self.tutor_user = User.objects.create_user(email="tutor3@example.com", password="pw12345!", role=Role.TUTOR)

    def test_anonymous_user_redirected_to_login(self):
        response = self.client.get(reverse("student-create"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_non_parent_user_forbidden(self):
        self.client.login(username="tutor3@example.com", password="pw12345!")
        response = self.client.get(reverse("student-create"))
        self.assertEqual(response.status_code, 403)


class RoleRequiredDecoratorTests(TestCase):
    def test_allows_matching_role(self):
        @role_required(Role.PARENT)
        def dummy_view(request):
            return HttpResponse("ok")

        parent_user = User.objects.create_user(email="parent4@example.com", password="pw12345!", role=Role.PARENT)
        request = RequestFactory().get("/dummy/")
        request.user = parent_user

        response = dummy_view(request)
        self.assertEqual(response.status_code, 200)
