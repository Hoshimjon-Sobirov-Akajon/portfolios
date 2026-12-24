from django.urls import path
from . import views


urlpatterns = [
    path('', views.hope, name='hope'),
]