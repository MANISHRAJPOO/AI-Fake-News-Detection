from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("history/",views.history,name="history"),
    path("image/",views.image_prediction,name="image_prediction"),
    path(
    "url/",
    views.url_prediction,
    name="url_prediction"),

    path("dashboard/", views.dashboard, name="dashboard"),
]