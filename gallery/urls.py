from django.urls import path

from . import views

app_name = "gallery"

urlpatterns = [
    path("", views.catalog, name="catalog"),
    path("paintings/<slug:slug>/", views.painting, name="painting"),
]
