from django.urls import path, include
from .views import home, plane, phone, profile, edit, test, about

urlpatterns = [
    path('', home),
    path('plane', plane),
    path('phone', phone),
    path('profile/<str:username>', profile),
    path('edit/<int:id>', edit),
    path('test', test),
    path('about', about),
]
