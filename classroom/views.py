from django.urls import reverse_lazy
from django.views.generic import *

from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    UserPassesTestMixin
)

from .models import ClassRoom
from .forms import ClassForm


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


class ClassList(
    AdminTeacherMixin,
    ListView
):

    model = ClassRoom

    template_name = "classroom/list.html"

    context_object_name = "classes"


class ClassCreate(
    AdminTeacherMixin,
    CreateView
):

    model = ClassRoom

    form_class = ClassForm

    template_name = "classroom/form.html"

    success_url = reverse_lazy(
        "classes"
    )


class ClassUpdate(
    AdminTeacherMixin,
    UpdateView
):

    model = ClassRoom

    form_class = ClassForm

    template_name = "classroom/form.html"

    success_url = reverse_lazy(
        "classes"
    )


class ClassDelete(
    AdminTeacherMixin,
    DeleteView
):

    model = ClassRoom

    template_name = "classroom/delete.html"

    success_url = reverse_lazy(
        "classes"
    )