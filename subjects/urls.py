from django.urls import path
from .views import *

urlpatterns=[

path(
"",
SubjectList.as_view(),
name="subjects"
),

path(
"add/",
SubjectCreate.as_view(),
name="subject-add"
),

path(
"edit/<int:pk>/",
SubjectUpdate.as_view(),
name="subject-edit"
),

path(
"delete/<int:pk>/",
SubjectDelete.as_view(),
name="subject-delete"
),

]