from django.urls import path
from . import views

urlpatterns = [
    path("", views.about_bio, name="home"),
    path("about/bio/", views.about_bio, name="about_bio"),
    path("about/facts/", views.about_facts, name="about_facts"),
    path("city/overview/", views.city_overview, name="city_overview"),
    path("city/landmarks/", views.city_landmarks, name="city_landmarks"),
]