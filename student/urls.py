from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("list/", views.student_list, name="student_list"),
    path("create/", views.student_create, name="student_create"),
    path("student/<int:mpar_pk>/", views.student_detail, name="student_detail"),
    path("update/<int:mpar_pk>/", views.student_update, name="student_update"),
    path("delete/<int:mpar_pk>/", views.student_delete, name="student_delete"),
]
