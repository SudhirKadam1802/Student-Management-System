from django.contrib import admin
from django.urls import path, include
from .views import dashboard

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", dashboard, name="dashboard"),
    
    # App-specific routes
    path("teachers/", include("teachers.urls")),
    path("students/", include("students.urls")),
    path("classes/", include("classroom.urls")),
    path("subjects/", include("subjects.urls")),
    path("accounts/",include("accounts.urls")),
]