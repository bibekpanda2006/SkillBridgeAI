from django.urls import path
from . import views


urlpatterns = [

    path(
        "",
        views.achievement_list,
        name="achievement_list"
    ),

    path(
        "add/",
        views.achievement_create,
        name="achievement_create"
    ),

    path(
        "<int:pk>/",
        views.achievement_detail,
        name="achievement_detail"
    ),

]