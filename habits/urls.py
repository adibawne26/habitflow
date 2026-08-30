from django.urls import path

from . import views


urlpatterns = [
    path("", views.index, name="index"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("register/", views.register, name="register"),
    path("habit/create/", views.create_habit, name="create_habit"),
    path("habit/<int:habit_id>/complete/", views.complete_habit, name="complete_habit"),
    path("habit/<int:habit_id>/edit/", views.edit_habit, name="edit_habit"),
]