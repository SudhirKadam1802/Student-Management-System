from django.urls import path
from .views import *

urlpatterns=[

path(
"",
ClassList.as_view(),
name="classes"
),

path(
"add/",
ClassCreate.as_view(),
name="class-add"
),

path(
"edit/<int:pk>/",
ClassUpdate.as_view(),
name="class-edit"
),

path(
"delete/<int:pk>/",
ClassDelete.as_view(),
name="class-delete"
),

]