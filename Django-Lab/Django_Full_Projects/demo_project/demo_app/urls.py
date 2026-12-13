from django.urls import path  # type: ignore[import-untyped]
from demo_app import views

urlpatterns = [
    path('', views.index, name = "index"),
]