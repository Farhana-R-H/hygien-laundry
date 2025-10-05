from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('track-order/', views.track_order, name='track_order'),
    path("coming-soon/", views.coming_soon, name="coming_soon"),
    path('schedule-pickup/', views.schedule_pickup, name='schedule_pickup'),
]
