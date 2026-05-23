from django.urls import reverse_lazy
from django.views.generic import *

from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    UserPassesTestMixin
)

from .models import Student
from .forms import StudentForm


# Permission
class AdminTeacherMixin(
    LoginRequiredMixin,
    UserPassesTestMixin
):

    def test_func(self):

        return (

            self.request.user.groups.filter(
                name="Admin"
            ).exists()

            or

            self.request.user.groups.filter(
                name="Teacher"
            ).exists()

        )


# LIST
class StudentList(
    AdminTeacherMixin,
    ListView
):

    model = Student

    template_name = "students/list.html"

    context_object_name = "students"


# CREATE
class StudentCreate(
    AdminTeacherMixin,
    CreateView
):

    model = Student

    form_class = StudentForm

    template_name = "students/form.html"

    success_url = reverse_lazy(
        "students"
    )


# UPDATE
class StudentUpdate(
    AdminTeacherMixin,
    UpdateView
):

    model = Student

    form_class = StudentForm

    template_name = "students/form.html"

    success_url = reverse_lazy(
        "students"
    )


# DELETE
class StudentDelete(
    AdminTeacherMixin,
    DeleteView
):

    model = Student

    template_name = "students/delete.html"

    success_url = reverse_lazy(
        "students"
    )