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
    path("teachers/", views.teacher_list, name="teacher_list"),
    path("teachers/create/", views.teacher_create, name="teacher_create"),
    path("teachers/teacher/<int:mpar_pk>/", views.teacher_detail, name="teacher_detail"),
    path("teachers/update/<int:mpar_pk>/", views.teacher_update, name="teacher_update"),
    path("teachers/delete/<int:mpar_pk>/", views.teacher_delete, name="teacher_delete"),
]
