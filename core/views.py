from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from students.models import Student

from accounts.utils import *


@login_required
def dashboard(request):

    if is_admin(request.user):

        return render(
            request,
            "dashboard/admin.html"
        )


    elif is_teacher(request.user):

        return render(
            request,
            "dashboard/teacher.html"
        )


    try:

        student = Student.objects.get(
            user=request.user
        )

    except Student.DoesNotExist:

        student = None


    return render(

        request,

        "dashboard/student.html",

        {

            "student": student

        }

    )