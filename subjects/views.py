from django.urls import reverse_lazy
from django.views.generic import *

from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    UserPassesTestMixin
)

from .models import Subject
from .forms import SubjectForm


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


class SubjectList(
    AdminTeacherMixin,
    ListView
):

    model = Subject

    template_name = "subjects/list.html"

    context_object_name = "subjects"


class SubjectCreate(
    AdminTeacherMixin,
    CreateView
):

    model = Subject

    form_class = SubjectForm

    template_name = "subjects/form.html"

    success_url = reverse_lazy(
        "subjects"
    )


class SubjectUpdate(
    AdminTeacherMixin,
    UpdateView
):

    model = Subject

    form_class = SubjectForm

    template_name = "subjects/form.html"

    success_url = reverse_lazy(
        "subjects"
    )


class SubjectDelete(
    AdminTeacherMixin,
    DeleteView
):

    model = Subject

    template_name = "subjects/delete.html"

    success_url = reverse_lazy(
        "subjects"
    )