from django.urls import path
from .views import *

urlpatterns=[

path(
"",
TeacherList.as_view(),
name="teachers"
),

path(
"add/",
TeacherCreate.as_view(),
name="teacher-add"
),

path(
"edit/<int:pk>/",
TeacherUpdate.as_view(),
name="teacher-edit"
),

path(
"delete/<int:pk>/",
TeacherDelete.as_view(),
name="teacher-delete"
),

]