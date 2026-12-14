from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path("", RedirectView.as_view(url="/students/", permanent=False)),
    path("admin/", admin.site.urls),
    path("students/", include("student.urls")),
    path("students/", include("teacher.urls")),
]
