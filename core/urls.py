from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.task_list, name="task_list"),
   
    path("login/", auth_views.LoginView.as_view(), name="login"),
    path(
         "logout/",
         auth_views.LogoutView.as_view(next_page="/login/"),
         name="logout",
    ),
    path("register/", views.register, name="register"),
    path("delete/<int:task_id>/", views.delete_task, name="delete_task"),
    path("edit/<int:task_id>/", views.edit_task, name="edit_task"),
    path("toggle/<int:task_id>/", views.toggle_task, name="toggle_task"),
]