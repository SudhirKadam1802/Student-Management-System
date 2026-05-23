from django.urls import reverse_lazy
from django.views.generic import *
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from .models import Teacher
from .forms import TeacherForm


class AdminOnlyMixin(LoginRequiredMixin, UserPassesTestMixin):

    def test_func(self):
        return self.request.user.groups.filter(
            name="Admin"
        ).exists()


class TeacherList(AdminOnlyMixin, ListView):

    model=Teacher

    template_name="teachers/list.html"

    context_object_name="teachers"


class TeacherCreate(AdminOnlyMixin, CreateView):

    model=Teacher

    form_class=TeacherForm

    template_name="teachers/form.html"

    success_url=reverse_lazy(
        "teachers"
    )


class TeacherUpdate(AdminOnlyMixin, UpdateView):

    model=Teacher

    form_class=TeacherForm

    template_name="teachers/form.html"

    success_url=reverse_lazy(
        "teachers"
    )


class TeacherDelete(AdminOnlyMixin, DeleteView):

    model=Teacher

    template_name="teachers/delete.html"

    success_url=reverse_lazy(
        "teachers"
    )