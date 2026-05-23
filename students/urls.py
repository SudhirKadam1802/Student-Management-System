from django.urls import path
from .views import *

urlpatterns=[

path(
"",
StudentList.as_view(),
name="students"
),

path(
"add/",
StudentCreate.as_view(),
name="student-add"
),

path(
"edit/<int:pk>/",
StudentUpdate.as_view(),
name="student-edit"
),

path(
"delete/<int:pk>/",
StudentDelete.as_view(),
name="student-delete"
),

]