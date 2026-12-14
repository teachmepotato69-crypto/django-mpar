from django.urls import path

from . import views

urlpatterns = [
    path("teachers/", views.teacher_list, name="teacher_list"),
    path("teachers/create/", views.teacher_create, name="teacher_create"),
    path("teachers/teacher/<int:mpar_pk>/", views.teacher_detail, name="teacher_detail"),
    path("teachers/update/<int:mpar_pk>/", views.teacher_update, name="teacher_update"),
    path("teachers/delete/<int:mpar_pk>/", views.teacher_delete, name="teacher_delete"),
]
