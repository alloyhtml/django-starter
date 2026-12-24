from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("tasks", views.add, name="add"),
    path("tasks/<int:pk>/toggle", views.toggle, name="toggle"),
    path("tasks/<int:pk>/delete", views.delete, name="delete"),
]
